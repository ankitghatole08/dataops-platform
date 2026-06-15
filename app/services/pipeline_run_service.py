from datetime import datetime
import uuid

from app.config.database import SessionLocal
from app.models.pipeline_run_model import PipelineRun


class PipelineRunService:

    def __init__(self):
        self.session = SessionLocal()

    def start_run(self):
        return str(uuid.uuid4())

    def save_run(self, run_id, status, records_loaded, anomalies_found, duration):

        try:

            run = PipelineRun(
                run_id=run_id,
                status=status,
                records_loaded=records_loaded,
                anomalies_found=anomalies_found,
                duration_seconds=duration,
                timestamp=datetime.utcnow()
            )

            self.session.add(run)
            self.session.commit()

        except Exception as e:

            self.session.rollback()
            print(f"Run save failed: {e}")

        finally:

            self.session.close()