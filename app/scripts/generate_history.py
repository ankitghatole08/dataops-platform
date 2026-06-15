import time

from app.services.pipeline_service import PipelineService
from app.utils.logger import logger


service = PipelineService()

logger.info("Generating historical crypto data...")

for i in range(50):

    logger.info(f"Run {i+1}/50")

    service.run_crypto_pipeline()

    time.sleep(5)

logger.info("Historical data generation completed")