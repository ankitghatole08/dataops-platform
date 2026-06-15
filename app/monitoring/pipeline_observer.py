import time
from datetime import datetime

from app.config.database import SessionLocal
from app.models.pipeline_run_model import PipelineRun


class PipelineObserver:

    def __init__(self):

        self.start_time = None
        self.end_time = None
        self.run_id = None
        self.records_loaded = 0
        self.status = "RUNNING"

    # ==========================================
    # START PIPELINE
    # ==========================================

    def start(self):

        self.start_time = time.time()

        self.run_id = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        print(
            f"🚀 PIPELINE STARTED | RUN_ID: {self.run_id}"
        )

    # ==========================================
    # END PIPELINE
    # ==========================================

    def end(
        self,
        records_loaded,
        status="SUCCESS"
    ):

        self.end_time = time.time()

        self.records_loaded = records_loaded

        self.status = status

        duration = round(
            self.end_time - self.start_time,
            2
        )

        print("\n📊 PIPELINE SUMMARY")
        print(f"RUN ID          : {self.run_id}")
        print(f"STATUS          : {self.status}")
        print(f"RECORDS LOADED  : {self.records_loaded}")
        print(f"DURATION (sec)  : {duration}")

        self.save_run(duration)

    # ==========================================
    # SAVE TO DATABASE
    # ==========================================

    def save_run(self, duration):

        session = SessionLocal()

        try:

            run = PipelineRun(
                run_id=self.run_id,
                status=self.status,
                records_loaded=self.records_loaded,
                duration_seconds=duration
            )

            session.add(run)

            session.commit()

            print(
                "✅ Pipeline run saved to database"
            )

        except Exception as e:

            session.rollback()

            print(
                f"❌ Failed to save pipeline run: {e}"
            )

        finally:

            session.close()