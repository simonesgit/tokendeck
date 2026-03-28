import random


PROVIDERS_INFO = {
    'volcano_engine': {'name': 'Volcengine', 'color': '#ff6b6b'},
    'openai': {'name': 'OpenAI', 'color': '#10a37f'},
    'tencent': {'name': 'Tencent', 'color': '#126699'},
    'alibaba': {'name': 'Alibaba', 'color': '#ff6a00'},
    'baidu': {'name': 'Baidu', 'color': '#2932e1'},
}


MOCK_PROVIDERS = {
    'volcano_engine': {
        'models': [
            {'id': 'doubao-seed-2-0-mini', 'name': 'Doubao 2.0 Mini', 'quota': 1000000000, 'used': 156000000, 'status': 'normal'},
            {'id': 'doubao-seed-1-5-flash', 'name': 'Doubao 1.5 Flash', 'quota': 500000000, 'used': 89000000, 'status': 'normal'},
            {'id': 'doubao-seed-2-0-flash', 'name': 'Doubao 2.0 Flash', 'quota': 800000000, 'used': 720000000, 'status': 'warning'},
            {'id': 'doubao-pro-1-5', 'name': 'Doubao Pro 1.5', 'quota': 300000000, 'used': 300000000, 'status': 'exhausted'},
        ]
    },
    'openai': {
        'models': [
            {'id': 'gpt-4o', 'name': 'GPT-4o', 'quota': 1000000000, 'used': 847200000, 'status': 'warning'},
            {'id': 'gpt-4o-mini', 'name': 'GPT-4o Mini', 'quota': 500000000, 'used': 123000000, 'status': 'normal'},
            {'id': 'gpt-4-turbo', 'name': 'GPT-4 Turbo', 'quota': 200000000, 'used': 200000000, 'status': 'exhausted'},
            {'id': 'gpt-3.5-turbo', 'name': 'GPT-3.5 Turbo', 'quota': 1000000000, 'used': 890000000, 'status': 'warning'},
        ]
    },
    'tencent': {
        'models': [
            {'id': 'hunyuan-pro', 'name': 'Hunyuan Pro', 'quota': 500000000, 'used': 89000000, 'status': 'normal'},
            {'id': 'hunyuan-standard', 'name': 'Hunyuan Standard', 'quota': 300000000, 'used': 456000000, 'status': 'warning'},
            {'id': 'hunyuan-lite', 'name': 'Hunyuan Lite', 'quota': 200000000, 'used': 32000000, 'status': 'normal'},
            {'id': 'hunyuan-code', 'name': 'Hunyuan Code', 'quota': 100000000, 'used': 100000000, 'status': 'exhausted'},
        ]
    },
    'alibaba': {
        'models': [
            {'id': 'qwen-plus', 'name': 'Qwen Plus', 'quota': 800000000, 'used': 234000000, 'status': 'normal'},
            {'id': 'qwen-turbo', 'name': 'Qwen Turbo', 'quota': 500000000, 'used': 789000000, 'status': 'warning'},
            {'id': 'qwen-max', 'name': 'Qwen Max', 'quota': 300000000, 'used': 300000000, 'status': 'exhausted'},
            {'id': 'qwen-vl-plus', 'name': 'Qwen VL Plus', 'quota': 200000000, 'used': 67000000, 'status': 'normal'},
        ]
    },
    'baidu': {
        'models': [
            {'id': 'ernie-4-0', 'name': 'ERNIE 4.0', 'quota': 600000000, 'used': 123000000, 'status': 'normal'},
            {'id': 'ernie-3-5', 'name': 'ERNIE 3.5', 'quota': 400000000, 'used': 345000000, 'status': 'warning'},
            {'id': 'ernie-lite', 'name': 'ERNIE Lite', 'quota': 200000000, 'used': 89000000, 'status': 'normal'},
            {'id': 'ernie-speed', 'name': 'ERNIE Speed', 'quota': 150000000, 'used': 150000000, 'status': 'exhausted'},
        ]
    },
}


def get_mock_provider_usage(provider_id):
    if provider_id not in MOCK_PROVIDERS:
        return None

    models = MOCK_PROVIDERS[provider_id]['models']
    total_quota = sum(m['quota'] for m in models)
    total_used = sum(m['used'] for m in models)

    return {
        'total': total_quota,
        'used': total_used,
        'remaining': total_quota - total_used,
        'percent': (total_used / total_quota) * 100 if total_quota > 0 else 0
    }


def get_mock_models(provider_id):
    if provider_id not in MOCK_PROVIDERS:
        return []

    return MOCK_PROVIDERS[provider_id]['models']


def get_all_mock_providers():
    return MOCK_PROVIDERS
