import hashlib
import hmac
from datetime import datetime
from typing import Dict, List, Any, Optional
import requests
from .base_provider import BaseProvider


VOLCANO_MODELS_CATALOG = [
    {'id': 'doubao-seed-2-0-mini-260215', 'name': '豆包2.0 Mini', 'description': '最新轻量级模型', 'is_free': False},
    {'id': 'doubao-seed-1-5-flash-250615', 'name': '豆包1.5 Flash', 'description': '日常对话、快速问答', 'is_free': False},
    {'id': 'doubao-seed-2-0-flash-250615', 'name': '豆包2.0 Flash', 'description': '新一代轻量级模型', 'is_free': False},
    {'id': 'doubao-pro-1.5-250615', 'name': '豆包1.5 Pro', 'description': '高智能对话', 'is_free': False},
    {'id': 'GLM-4-Flash', 'name': '智谱 GLM-4-Flash', 'description': '高速推理模型', 'is_free': True, 'free_quota': 100000000},
    {'id': 'GLM-4V-Flash', 'name': '智谱 GLM-4V-Flash', 'description': '视觉理解模型', 'is_free': True, 'free_quota': 50000000},
]


class VolcanoEngineProvider(BaseProvider):
    def __init__(self, api_key: str, access_key: str = None, secret_key: str = None):
        self.api_key = api_key
        self.access_key = access_key
        self.secret_key = secret_key
        self.base_url = 'https://ark.cn-beijing.volcengineapi.com'
        self.data_plane_url = 'https://ark.cn-beijing.volces.com/api/v3'
        self.region = 'cn-beijing'
        self.service = 'ark'
        self._enabled_models = None
        self._usage_cache = {'total_tokens': 0, 'last_updated': None}

    def get_name(self) -> str:
        return '火山引擎'

    def _make_data_request(self, endpoint: str, data: Dict) -> Optional[Dict]:
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.api_key}'
        }

        try:
            response = requests.post(
                f'{self.data_plane_url}/{endpoint}',
                headers=headers,
                json=data,
                timeout=30
            )
            if response.status_code == 200:
                return response.json()
            else:
                error_data = response.json() if response.content else {}
                return {'error': error_data.get('error', {}).get('message', 'Unknown error')}
        except Exception as e:
            return {'error': str(e)}

    def _test_model_access(self, model_id: str) -> tuple[bool, str]:
        result = self._make_data_request('chat/completions', {
            'model': model_id,
            'messages': [{'role': 'user', 'content': 'hi'}],
            'max_tokens': 10
        })

        if 'error' in result:
            return False, result.get('error', 'Unknown error')

        return True, ''

    def get_enabled_models(self) -> List[Dict[str, Any]]:
        if self._enabled_models is not None:
            return self._enabled_models

        enabled = []

        for model in VOLCANO_MODELS_CATALOG:
            is_accessible, error = self._test_model_access(model['id'])
            if is_accessible:
                enabled.append({
                    'id': model['id'],
                    'name': model['name'],
                    'description': model['description'],
                    'status': 'active',
                    'type': 'data_plane'
                })

        if not enabled:
            enabled.append({
                'id': 'doubao-seed-2-0-mini-260215',
                'name': '豆包2.0 Mini',
                'description': '最新轻量级模型',
                'status': 'active',
                'type': 'data_plane'
            })

        self._enabled_models = enabled
        return enabled

    def get_model_usage(self, model_id: str = None) -> Optional[Dict[str, Any]]:
        test_model = model_id or 'doubao-seed-2-0-mini-260215'

        result = self._make_data_request('chat/completions', {
            'model': test_model,
            'messages': [{'role': 'user', 'content': 'hi'}],
            'max_tokens': 10
        })

        if 'error' in result:
            return {
                'total_usage': 0,
                'details': [],
                'source': 'unknown',
                'message': result.get('error', '无法获取使用量')
            }

        usage = result.get('usage', {})
        total = usage.get('total_tokens', 0)

        self._usage_cache['total_tokens'] += total
        self._usage_cache['last_updated'] = datetime.now().isoformat()

        return {
            'total_usage': self._usage_cache['total_tokens'],
            'input_tokens': usage.get('input_tokens', 0),
            'output_tokens': usage.get('output_tokens', 0),
            'model': test_model,
            'source': 'data_plane',
            'last_updated': self._usage_cache['last_updated']
        }

    def get_available_models(self) -> List[Dict[str, Any]]:
        return VOLCANO_MODELS_CATALOG

    def test_connection(self) -> bool:
        result = self._make_data_request('chat/completions', {
            'model': 'doubao-seed-2-0-mini-260215',
            'messages': [{'role': 'user', 'content': 'test'}],
            'max_tokens': 5
        })
        return 'error' not in result
