from sqlalchemy.orm import sessionmaker
from app.config.database import engine
from app.models.crypto_model import CryptoPrice

Session = sessionmaker(bind=engine)

class CryptoLoader:

    def load(self, data):

        session = Session()

        try:
            for item in data:
                record = CryptoPrice(
                    coin=item["coin"],
                    price_usd=item["price_usd"],
                    timestamp=item["timestamp"]
                )

                session.add(record)

            session.commit()
            print("Data inserted successfully")

        except Exception as e:
            session.rollback()
            print("Error:", e)

        finally:
            session.close()