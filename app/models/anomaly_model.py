from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from app.models.crypto_model import Base
from app.config.database import Base

class CryptoAnomaly(Base):

    __tablename__ = "crypto_anomalies"

    id = Column(Integer, primary_key=True, index=True)

    coin = Column(String)

    price_usd = Column(Float)

    anomaly_score = Column(Float)

    detected_at = Column(DateTime, default=datetime.utcnow)