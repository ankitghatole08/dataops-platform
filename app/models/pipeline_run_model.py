from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from app.config.database import Base


class PipelineRun(Base):

    __tablename__ = "pipeline_runs"

    id = Column(Integer, primary_key=True, index=True)

    run_id = Column(String, unique=True, index=True)

    status = Column(String)  # SUCCESS / FAILED

    records_loaded = Column(Integer, default=0)

    anomalies_found = Column(Integer, default=0)

    duration_seconds = Column(Float, default=0.0)

    timestamp = Column(DateTime, default=datetime.utcnow)