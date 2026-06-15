from app.models.crypto_model import Base
from app.config.database import engine
from app.utils.logger import logger
from app.models.crypto_model import CryptoPrice
from app.models.anomaly_model import CryptoAnomaly


def init_db():
    try:
        logger.info("🔧 Initializing database schema...")

        # IMPORTANT: ensures all models are registered
        Base.metadata.create_all(bind=engine)

        logger.info("✅ Database schema ready")

    except Exception as e:
        logger.error(f"DB init failed: {str(e)}")
        raise