from __future__ import annotations
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.config import env
from dashboard.athena_client import load_local_metrics
from dashboard.charts import anomaly_severity_chart, pass_fail_chart, row_count_over_time_chart
st.set_page_config(page_title="AI Data Observability Platform", layout="wide")
st.title("AI Data Observability Platform (AWS V2)")
st.caption("Monitoring data quality, anomalies, and AI-generated incident reports")
metrics, anomalies, reports = load_local_metrics(env("LOCAL_METRICS_DIR","./dashboard/local_data"))
c1,c2,c3=st.columns(3)
c1.metric("Quality Metrics", 0 if metrics.empty else len(metrics))
c2.metric("Anomalies", 0 if anomalies.empty else len(anomalies))
c3.metric("Incident Reports", 0 if reports.empty else len(reports))
st.header("Latest anomalies")
if anomalies.empty:
    st.info("No anomalies found yet.")
else:
    st.dataframe(anomalies, use_container_width=True)
st.header("Quality status summary")
if not metrics.empty:
    st.plotly_chart(pass_fail_chart(metrics), use_container_width=True)
    line = row_count_over_time_chart(metrics)
    if line is not None: st.plotly_chart(line, use_container_width=True)
else:
    st.info("No quality metrics available.")
st.header("Anomaly severity")
sev = anomaly_severity_chart(anomalies)
if sev is not None: st.plotly_chart(sev, use_container_width=True)
else: st.info("No anomaly severity chart available.")
st.header("AI incident reports")
if reports.empty:
    st.info("No reports generated yet.")
else:
    st.dataframe(reports, use_container_width=True)
