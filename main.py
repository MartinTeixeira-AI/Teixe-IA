from config.settings import API_ENV
from config.api_config import get_marketdata_api_key

def main():
    api_key = get_marketdata_api_key
    
    print('Entorno: ', API_ENV)
    print('API key cargada: ', 'SI' if api_key else 'NO' )
    print('Sistema inicializado correctamente')

if __name__== '__main__':
    main()