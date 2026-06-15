import pandas as pd

from sklearn.ensemble import IsolationForest
from sqlalchemy import text

from app.alerts.alert_service import AlertService

from app.config.database import engine
from app.config.database import SessionLocal

from app.models.anomaly_model import CryptoAnomaly

from app.utils.logger import logger


class AnomalyDetector:

    # =====================================================
    # DETECT ANOMALIES
    # =====================================================

    def detect(self, return_data=False):

        logger.info("Starting anomaly detection")

        # ---------------- LOAD DATA ----------------

        query = text("""
            SELECT coin, price_usd, timestamp
            FROM crypto_prices
        """)

        df = pd.read_sql(query, engine)

        # ---------------- VALIDATION ----------------

        if len(df) < 10:

            logger.warning("Not enough data for anomaly detection")

            if return_data:
                return pd.DataFrame()

            return

        # ---------------- MODEL ----------------

        model = IsolationForest(
            contamination=0.05,
            random_state=42
        )

        df["prediction"] = model.fit_predict(
            df[["price_usd"]]
        )

        anomalies = df[df["prediction"] == -1]

        logger.info(
            f"Anomalies found: {len(anomalies)}"
        )

        # ---------------- STORE ANOMALIES ----------------

        self.save_anomalies(anomalies)


        # ---------------- RETURN DATA ----------------

        if return_data:
            return anomalies

    # =====================================================
    # SAVE ANOMALIES
    # =====================================================

    def save_anomalies(self, anomalies):

        if len(anomalies) == 0:

            logger.info("No anomalies to store")

            return

        session = SessionLocal()

        try:

            for _, row in anomalies.iterrows():

                anomaly = CryptoAnomaly(
                    coin=row["coin"],
                    price_usd=row["price_usd"],
                    anomaly_score=-1
                )

                session.add(anomaly)

            session.commit()

            logger.info(
                "Anomalies stored successfully"
            )

        except Exception as e:

            session.rollback()

            logger.error(
                f"Anomaly storage failed: {str(e)}"
            )

        finally:

            session.close()