from app.validation.crypto_validator import CryptoValidator

class BatchValidator:

    @staticmethod
    def validate_batch(data):
        """
        Validate list of crypto records
        """

        valid_records = []

        for record in data:
            try:
                CryptoValidator.validate(record)
                valid_records.append(record)

            except Exception as e:
                print(f"Invalid record skipped: {record} | Reason: {e}")

        return valid_records