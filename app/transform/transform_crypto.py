from datetime import datetime

class CryptoTransformer:

    def transform(self, raw_data):
        """
        Converts raw API response into structured records
        """

        transformed_data = []

        for coin, values in raw_data.items():

            record = {
                "coin": coin,
                "price_usd": values["usd"],
                "timestamp": datetime.utcnow()
            }

            transformed_data.append(record)

        return transformed_data