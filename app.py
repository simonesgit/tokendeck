from flask import Flask, render_template, jsonify, request
from config import Config
from providers.mock_data import (
    get_mock_provider_usage,
    get_mock_models,
    get_all_mock_providers,
    PROVIDERS_INFO
)

app = Flask(__name__)
app.config.from_object(Config)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/providers', methods=['GET'])
def get_providers():
    providers = []
    for mock_id in get_all_mock_providers().keys():
        info = PROVIDERS_INFO.get(mock_id, {'name': mock_id})
        providers.append({
            'id': mock_id,
            'name': info.get('name', mock_id),
            'configured': True,
            'is_real': False
        })
    return jsonify({'providers': providers})


@app.route('/api/<provider_name>/models', methods=['GET'])
def get_models(provider_name: str):
    models = get_mock_models(provider_name)
    return jsonify({'models': models, 'is_real': False})


@app.route('/api/<provider_name>/usage', methods=['GET'])
def get_usage(provider_name: str):
    usage = get_mock_provider_usage(provider_name)
    if usage:
        usage['is_real'] = False
        return jsonify(usage)
    return jsonify({'error': 'Not found', 'is_real': False})


@app.route('/api/<provider_name>/test', methods=['GET'])
def test_connection(provider_name: str):
    if provider_name in get_all_mock_providers():
        return jsonify({'success': True, 'message': 'Mock data'})
    return jsonify({'success': False, 'message': 'Not found'})


@app.route('/api/all/models', methods=['GET'])
def get_all_models():
    result = []
    for mock_id, provider_data in get_all_mock_providers().items():
        info = PROVIDERS_INFO.get(mock_id, {'name': mock_id})
        for model in provider_data['models']:
            result.append({
                **model,
                'provider_id': mock_id,
                'provider_name': info.get('name', mock_id)
            })
    return jsonify({'models': result})


@app.route('/api/recommendations', methods=['GET'])
def get_recommendations():
    recommendations = [
        {'id': 'qwen-plus', 'name': 'Qwen Plus (Alibaba)', 'description': '通义千问Plus - 免费100M tokens', 'free_quota': 100000000},
        {'id': 'hunyuan-pro', 'name': 'Hunyuan Pro (Tencent)', 'description': '腾讯混元Pro - 免费50M tokens', 'free_quota': 50000000},
        {'id': 'ernie-4-0', 'name': 'ERNIE 4.0 (Baidu)', 'description': '文心一言4.0 - 免费200M tokens', 'free_quota': 200000000},
        {'id': 'doubao-pro', 'name': 'Doubao Pro (Volcengine)', 'description': '豆包Pro - 免费80M tokens', 'free_quota': 80000000},
    ]
    return jsonify({'recommendations': recommendations})


if __name__ == '__main__':
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
