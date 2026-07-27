"""
Configuration file for PiHR Dashboard
"""

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-12345')
    API_BASE_URL = os.environ.get('API_BASE_URL', 'https://api.pihr.xyz/api/v2')
    API_TOKEN = os.environ.get('API_TOKEN', '')
    DEBUG = os.environ.get('DEBUG', 'True').lower() == 'true'
    
    # Headers for API requests
    HEADERS = {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
    }
    
    if API_TOKEN:
        HEADERS['Authorization'] = f'Bearer {API_TOKEN}'

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}