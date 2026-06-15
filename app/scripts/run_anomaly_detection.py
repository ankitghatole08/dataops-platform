from app.ml.anomaly_detector import AnomalyDetector


def main():

    print("\n🚀 Starting anomaly detection...\n")

    detector = AnomalyDetector()

    anomalies = detector.detect()

    if len(anomalies) == 0:
        print("✅ No anomalies detected")
    else:
        print(f"🚨 Anomalies detected: {len(anomalies)}")

        detector.save_anomalies(anomalies)

        print("✅ Anomalies saved successfully")


if __name__ == "__main__":
    main()