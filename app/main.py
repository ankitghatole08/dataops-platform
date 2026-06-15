from app.services.pipeline_service import PipelineService
from app.models.crypto_model import Base
from app.config.database import engine
from app.utils.logger import logger


def init_db():

    logger.info("Creating database tables if not exist")

    Base.metadata.create_all(bind=engine)


def main():

    try:

        logger.info("Application started")

        init_db()

        service = PipelineService()

        service.run_crypto_pipeline()

        logger.info("Application completed successfully")

    except Exception as e:

        logger.error(f"Application failed: {str(e)}")

        raise


if __name__ == "__main__":
    main()