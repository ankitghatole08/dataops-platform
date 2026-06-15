import requests
from app.utils.retry import retry

class CryptoAPI:

    BASE_URL = "https://api.coingecko.com/api/v3/simple/price"

    def fetch(self, coins):
        params = {
            "ids": ",".join(coins),
            "vs_currencies": "usd"
        }

        response = requests.get(self.BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    def get_prices(self, coins):
        return retry(lambda: self._fetch(coins))

if __name__ == "__main__":
    api = CryptoAPI()
    data = api.get_prices(["bitcoin", "ethereum"])
    print("Fetched Data:")
    print(data)