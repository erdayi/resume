"""
在线简历系统配置文件
"""
import os

class Config:
    """基础配置类"""

    # Flask配置
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'

    # 应用配置
    APP_NAME = '在线简历系统'
    VERSION = '1.0.0'

    # 文件路径
    RESUME_FILE = 'resume_data.json'
    GIT_REPO_PATH = '.'

    # Git配置
    GIT_REMOTE_NAME = os.getenv('GIT_REMOTE_NAME', 'origin')
    GIT_BRANCH = os.getenv('GIT_BRANCH', 'main')

    # 服务器配置
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))

class ProductionConfig(Config):
    """生产环境配置"""

    DEBUG = False
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'production-secret-key-required'

class DevelopmentConfig(Config):
    """开发环境配置"""

    DEBUG = True

# 配置映射
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}

def get_config(config_name=None):
    """获取配置"""
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')

    return config.get(config_name, config['default'])
