import streamlit as st
import pandas as pd

from sqlalchemy import create_engine
from sqlalchemy import text

from app.utils.logger import logger

# =====================================================
# DATABASE
# =====================================================

DB_URL = "postgresql+psycopg2://postgres:admin@db:5432/postgres"

engine = create_engine(DB_URL)

st.set_page_config(
    page_title="DataOps Monitoring Dashboard",
    layout="wide"
)

st.title("🚀 DataOps Monitoring Dashboard")

# =====================================================
# LOAD FUNCTIONS
# =====================================================

@st.cache_data(ttl=60)
def load_crypto_data():

    try:

        query = text("""
            SELECT *
            FROM crypto_prices
            ORDER BY timestamp DESC
        """)

        with engine.connect() as conn:

            return pd.read_sql(query, conn)

    except Exception as e:

        logger.error(str(e))

        return pd.DataFrame()


@st.cache_data(ttl=60)
def load_pipeline_runs():

    try:

        query = text("""
            SELECT *
            FROM pipeline_runs
            ORDER BY timestamp DESC
        """)

        with engine.connect() as conn:

            return pd.read_sql(query, conn)

    except Exception as e:

        logger.error(str(e))

        return pd.DataFrame()


@st.cache_data(ttl=60)
def load_anomalies():

    try:

        query = text("""
            SELECT *
            FROM crypto_anomalies
            ORDER BY detected_at DESC
        """)

        with engine.connect() as conn:

            return pd.read_sql(query, conn)

    except Exception as e:

        logger.error(str(e))

        return pd.DataFrame()

# =====================================================
# LOAD DATA
# =====================================================

crypto_df = load_crypto_data()
runs_df = load_pipeline_runs()
anomaly_df = load_anomalies()

# =====================================================
# KPI SECTION
# =====================================================

st.header("📊 Pipeline KPIs")

col1, col2, col3, col4, col5 = st.columns(5)

total_runs = len(runs_df)

success_runs = len(
    runs_df[runs_df["status"] == "SUCCESS"]
) if not runs_df.empty else 0

success_rate = round(
    (success_runs / total_runs) * 100,
    2
) if total_runs > 0 else 0

records_processed = (
    runs_df["records_loaded"].sum()
    if not runs_df.empty else 0
)

anomalies_found = (
    runs_df["anomalies_found"].sum()
    if not runs_df.empty else 0
)

latest_status = (
    runs_df.iloc[0]["status"]
    if not runs_df.empty else "N/A"
)

col1.metric("Total Runs", total_runs)
col2.metric("Success Rate %", success_rate)
col3.metric("Records Processed", records_processed)
col4.metric("Anomalies Found", anomalies_found)
col5.metric("Latest Status", latest_status)

# =====================================================
# CRYPTO DATA
# =====================================================

st.header("📈 Latest Crypto Data")

if not crypto_df.empty:

    st.dataframe(
        crypto_df,
        use_container_width=True
    )

else:

    st.warning("No crypto data found")

# =====================================================
# PIPELINE RUN HISTORY
# =====================================================

st.header("⚙️ Pipeline Run History")

if not runs_df.empty:

    st.dataframe(
        runs_df,
        use_container_width=True
    )

else:

    st.warning("No pipeline runs found")

# =====================================================
# ANOMALY HISTORY
# =====================================================

st.header("🚨 Anomaly History")

if not anomaly_df.empty:

    st.dataframe(
        anomaly_df,
        use_container_width=True
    )

else:

    st.info("No anomalies recorded")

# =====================================================
# CHARTS
# =====================================================

st.header("📉 Monitoring Charts")

if not runs_df.empty:

    st.subheader("Records Processed Per Run")

    chart_df = runs_df.copy()

    chart_df["timestamp"] = pd.to_datetime(
        chart_df["timestamp"]
    )

    st.line_chart(
        chart_df.set_index("timestamp")[
            "records_loaded"
        ]
    )

    st.subheader("Anomalies Per Run")

    st.bar_chart(
        chart_df.set_index("timestamp")[
            "anomalies_found"
        ]
    )

# =====================================================
# PROJECT INFO
# =====================================================

st.header("ℹ️ Platform Information")

st.success("""
Phase 1 : ETL Foundation ✅

Phase 2 : Validation Layer ✅

Phase 3 : Dashboard ✅

Phase 4 : Historical Data Generation ✅

Phase 5 : Scheduler + Alerts ✅

Phase 6 : ML + Monitoring ✅
""")