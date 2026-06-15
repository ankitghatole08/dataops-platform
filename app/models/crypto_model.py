from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime
from app.config.database import Base
Base = declarative_base()

class CryptoPrice(Base):

    __tablename__ = "crypto_prices"

    id = Column(Integer, primary_key=True, autoincrement=True)
    coin = Column(String)
    price_usd = Column(Float)
    timestamp = Column(DateTime)