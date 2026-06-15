from apscheduler.schedulers.blocking import BlockingScheduler

from app.services.pipeline_service import PipelineService
from app.ml.anomaly_detector import AnomalyDetector

from app.utils.logger import logger


class SchedulerService:

    def __init__(self):

        self.scheduler = BlockingScheduler()

    # =====================================================
    # MAIN PIPELINE JOB
    # =====================================================

    def run_pipeline_job(self):

        logger.info("Starting scheduled pipeline job")

        try:

            # ---------------- RUN ETL ----------------

            pipeline = PipelineService()

            pipeline.run_crypto_pipeline()

            # ---------------- RUN ML ----------------

            detector = AnomalyDetector()

            anomalies = detector.detect()

            detector.save_anomalies(anomalies)

            logger.info("Scheduled job completed successfully")

        except Exception as e:

            logger.error(f"Scheduled job failed: {str(e)}")

    # =====================================================
    # START SCHEDULER
    # =====================================================

    def start(self):

        logger.info("Starting scheduler service")

        # Run every 1 minute
        self.scheduler.add_job(
            self.run_pipeline_job,
            'interval',
            minutes=1
        )

        self.scheduler.start()


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    service = SchedulerService()

    service.start()