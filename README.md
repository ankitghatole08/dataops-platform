# 🚀 DataOps Crypto Monitoring Platform

## 📌 Overview

The DataOps Crypto Monitoring Platform is an end-to-end data engineering project that collects cryptocurrency market data, validates and stores it in PostgreSQL, detects anomalies using Machine Learning, sends automated email alerts, and provides real-time monitoring through a Streamlit dashboard.

### Key Features
- Automated ETL Pipeline (Extract → Transform → Load)
- Data Validation Layer
- PostgreSQL Data Storage
- Historical Data Generation
- ML-Based Anomaly Detection (Isolation Forest)
- Automated Email Alerts
- Pipeline Run Tracking & Monitoring
- Interactive Streamlit Dashboard
- Dockerized Deployment

---

## 📸 Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/dashboard_overview.png)

### Pipeline Run History
![Pipeline Runs](screenshots/pipeline_runs.png)

### Anomaly History
![Anomaly History](screenshots/anomaly_history.png)

### Pipeline KPIs
![Monoitoring Charts](screenshots/monitoring.png)

### Email Alert
![Email Alert](screenshots/email_alert.png)

---

## 🏗️ Architecture

```text
                    +------------------+
                    |  Crypto API      |
                    +--------+---------+
                             |
                             v
                    +------------------+
                    | Extract Layer    |
                    +------------------+
                             |
                             v
                    +------------------+
                    | Transform Layer  |
                    +------------------+
                             |
                             v
                    +------------------+
                    | Validation Layer |
                    +------------------+
                             |
                             v
                    +------------------+
                    | PostgreSQL DB    |
                    +------------------+
                             |
          +------------------+------------------+
          |                                     |
          v                                     v
+----------------------+        +-------------------------+
| Streamlit Dashboard  |        | Anomaly Detection (ML) |
+----------------------+        +-----------+-------------+
                                            |
                                            v
                                 +------------------------+
                                 | Email Alert System     |
                                 +------------------------+
```

---


## 🛠️ Tech Stack

- Python
- PostgreSQL
- SQLAlchemy
- Pandas
- Scikit-Learn
- Streamlit
- Docker & Docker Compose
- SMTP (Gmail Alerts)

---

## 📂 Project Structure

```text
app/
├── alerts/
├── dashboard/
├── extract/
├── load/
├── ml/
├── models/
├── services/
├── transform/
├── validation/
└── main.py
```

---

## 🚀 Run the Project

### Start Services

```bash
docker-compose up --build -d
```

### Run Pipeline

```bash
docker-compose exec app python -m app.main
```

### Run Anomaly Detection

```bash
docker-compose exec app python -m app.scripts.run_anomaly_detection
```

### Open Dashboard

```text
http://localhost:8501
```

---

## 📊 Pipeline Monitoring

Each pipeline run stores:

- Run ID
- Status (Success/Failed)
- Records Loaded
- Anomalies Found
- Execution Duration
- Timestamp

This enables complete observability and operational monitoring.

---

## 📧 Alert Workflow

When anomalies are detected:

1. Isolation Forest identifies unusual records.
2. Anomalies are stored in PostgreSQL.
3. Email alerts are generated automatically.
4. Alert details are sent to configured recipients.

---

## 🎯 Skills Demonstrated

- Data Engineering
- ETL Development
- PostgreSQL
- Docker
- Streamlit
- Machine Learning
- Monitoring & Observability
- Automated Alerting
- DataOps Practices

---




