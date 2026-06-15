class CryptoValidator:

    @staticmethod
    def validate(record):
        """
        Validate single crypto record
        Expected format:
        {
            "coin": "bitcoin",
            "price_usd": 12345.67,
            "timestamp": datetime
        }
        """

        # 1. Check required keys
        required_keys = ["coin", "price_usd", "timestamp"]

        for key in required_keys:
            if key not in record:
                raise ValueError(f"Missing field: {key}")

        # 2. Null checks
        if record["coin"] is None:
            raise ValueError("coin is None")

        if record["price_usd"] is None:
            raise ValueError("price_usd is None")

        # 3. Type checks
        if not isinstance(record["price_usd"], (int, float)):
            raise ValueError("price_usd must be numeric")

        # 4. Business rule
        if record["price_usd"] <= 0:
            raise ValueError("price_usd must be > 0")

        return True