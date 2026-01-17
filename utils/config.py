from dotenv import load_dotenv
import os

load_dotenv()

api_env = os.getenv("API_ENV", "UAT")

if api_env == "PROD":
    API_KEY = os.getenv("MARKETDATA_API_KEY_PROD")
else:
    API_KEY = os.getenv("MARKETDATA_API_KEY_UAT")

print("Entorno:", api_env)
print("API KEY cargada:", API_KEY)