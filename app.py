import streamlit at st
import numpy as np
import pandas as pd
st.markdown("""
<style>
.big-font {
    font-size:28px !important;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

import streamlit as st
import pandas as pd

st.set_page_config(page_title="GridSense AI", layout="wide")

st.title("⚡ GridSense AI Dashboard")

# Load data
df = pd.read_csv("smart_meter_data.csv")

# Metrics
st.subheader("Overview")
col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))
col2.metric("Anomalies", int((df["anomaly"] == -1).sum()))
col3.metric("Issues Detected", int((df["issue"] != "Normal").sum()))

st.divider()

# Zone selection
zone = st.selectbox("Select Zone", df["zone"].unique())
zone_data = df[df["zone"] == zone]

# Graph
st.subheader(f"Zone {zone} Consumption")
st.line_chart(zone_data[["consumption", "predicted"]])

# Issues
st.subheader("Detected Issues")
issues = zone_data[zone_data["issue"] != "Normal"]

if len(issues) == 0:
    st.success("No issues detected")
else:
    st.warning("Issues found!")
    st.dataframe(issues)

# Summary
st.subheader("Summary")
st.write({
    "Total Records": len(zone_data),
    "Anomalies": int((zone_data["anomaly"] == -1).sum()),
    "Issues": len(issues)
})
