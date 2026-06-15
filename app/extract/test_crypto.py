from app.extract.crypto_api import CryptoAPI

api = CryptoAPI()
data = api.fetch()

print(data)