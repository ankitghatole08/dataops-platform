import os
import smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from app.utils.logger import logger


class AlertService:

    def __init__(self):

        self.sender_email = os.getenv("EMAIL_SENDER")
        self.sender_password = os.getenv("EMAIL_PASSWORD")
        self.receiver_email = os.getenv("EMAIL_RECEIVER")

    # =====================================================
    # SEND EMAIL
    # =====================================================

    def send_email(self, subject, body):

        try:

            logger.info("Connecting to SMTP server...")

            message = MIMEMultipart()

            message["From"] = self.sender_email
            message["To"] = self.receiver_email
            message["Subject"] = subject

            message.attach(MIMEText(body, "plain"))

            server = smtplib.SMTP("smtp.gmail.com", 587)

            logger.info("Starting TLS encryption")

            server.starttls()

            logger.info("Logging into email server")

            server.login(
                self.sender_email,
                self.sender_password
            )

            logger.info("Sending email alert")

            server.sendmail(
                self.sender_email,
                self.receiver_email,
                message.as_string()
            )

            server.quit()

            logger.info("📧 Email alert sent successfully")

            print("📧 Email alert sent successfully")

        except Exception as e:

            logger.error(f"❌ Email alert failed: {str(e)}")

            print(f"❌ Email alert failed: {str(e)}")

    # =====================================================
    # ALERT PROCESSING
    # =====================================================

    def send_alert(self, anomalies):

        if len(anomalies) == 0:

            logger.info("No alerts triggered")

            print("✅ No alerts triggered")

            return

        logger.warning(f"🚨 Anomalies detected: {len(anomalies)}")

        print(f"\n🚨 Anomalies detected: {len(anomalies)}")

        body = ""

        for _, row in anomalies.iterrows():

            body += f"""
Coin      : {row['coin']}
Price     : {row['price_usd']}
Timestamp : {row['timestamp']}

-------------------------

"""

        self.send_email(
            subject="🚨 Crypto Pipeline Anomaly Alert",
            body=body
        )