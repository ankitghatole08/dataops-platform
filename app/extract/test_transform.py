from app.extract.crypto_api import CryptoAPI
from app.transform.transform_crypto import CryptoTransformerp

# Step 1: Fetch raw data
api = CryptoAPI()
raw_data = api.fetch()

print("RAW DATA:")
print(raw_data)

# Step 2: Transform data
transformer = CryptoTransformer()
clean_data = transformer.transform(raw_data)

print("\nTRANSFORMED DATA:")
print(clean_data)