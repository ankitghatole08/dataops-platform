from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime

from app.services.pipeline_service import PipelineService
from app.utils.logger import logger


class PipelineScheduler:

    def __init__(self):

        self.scheduler = BackgroundScheduler()
        self.service = PipelineService()

    def start(self):

        logger.info("🚀 Scheduler started - running every 5 minutes")

        self.scheduler.add_job(
            self.run_pipeline,
            "interval",
            minutes=5,
            id="crypto_pipeline_job",
            replace_existing=True
        )

        self.scheduler.start()

    def run_pipeline(self):

        try:

            logger.info(f"⏱ Pipeline triggered at {datetime.now()}")

            self.service.run_crypto_pipeline()

        except Exception as e:

            logger.error(f"Scheduler pipeline failed: {str(e)}")