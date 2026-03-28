import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    VOLCANO_ENGINE_API_KEY = os.getenv('VOLCANO_ENGINE_API_KEY', '')
    VOLCANO_ENGINE_BASE_URL = 'https://ark.cn-beijing.volcengineapi.com'
    VOLCANO_ENGINE_REGION = 'cn-beijing'

    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'

    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
