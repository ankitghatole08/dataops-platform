import time
from app.utils.logger import logger
from app.extract.crypto_api import CryptoAPI
from app.transform.transform_crypto import CryptoTransformer
from app.load.load_crypto import CryptoLoader
from app.validation.batch_validator import BatchValidator
from app.alerts.alert_service import AlertService

from app.services.pipeline_run_service import PipelineRunService


class PipelineService:

    def run_crypto_pipeline(self):

        run_service = PipelineRunService()
        run_id = run_service.start_run()

        start_time = time.time()

        records_loaded = 0
        anomalies_found = 0

        try:

            logger.info(f"🚀 PIPELINE STARTED | RUN_ID: {run_id}")

            # ---------------- EXTRACT ----------------
            
            api = CryptoAPI()

            coins = [
                "bitcoin",
                "ethereum"
            ]

            raw_data = api.fetch(coins)

            logger.info("Data extracted successfully")

            # ---------------- TRANSFORM ----------------
            transformer = CryptoTransformer()
            clean_data = transformer.transform(raw_data)
            logger.info("Data transformed successfully")

            # ---------------- LOAD ----------------
            loader = CryptoLoader()
            loader.load(clean_data)
            logger.info("Data loaded successfully")

            records_loaded = len(clean_data)

            # ---------------- VALIDATION ----------------

            clean_data = BatchValidator.validate_batch(clean_data)

            logger.info(
                f"Validated records: {len(clean_data)}"
            )

            # ---------------- ANOMALY DETECTION + ALERT ----------------
            from app.ml.anomaly_detector import AnomalyDetector

            detector = AnomalyDetector()
            anomalies = detector.detect(return_data=True)

            anomalies_found = len(anomalies)

            alert_service = AlertService()
            alert_service.send_alert(anomalies)

            status = "SUCCESS"

            logger.info("PIPELINE COMPLETED SUCCESSFULLY")

        except Exception as e:

            status = "FAILED"
            logger.error(f"PIPELINE FAILED: {str(e)}")
            raise

        finally:

            duration = round(time.time() - start_time, 2)

            run_service.save_run(
                run_id=run_id,
                status=status,
                records_loaded=records_loaded,
                anomalies_found=anomalies_found,
                duration=duration
            )

            logger.info(f"📊 RUN SAVED | {run_id} | {status}")