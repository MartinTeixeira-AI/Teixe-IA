import os
from config.settings import API_ENV

def get_marketdata_api_key():
    if API_ENV == 'PROD':
        return os.getenv('DATA_API_KEY_PROD')
    return os.getenv('MARKETDATA_API_KEY_UAT')