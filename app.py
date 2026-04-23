import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import time

# ---------------- LOGIN ----------------
def login():
    st.title("🔐 GridSense AI Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "admin":
            st.session_state["logged_in"] = True
        else:
            st.error("Invalid credentials")

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    login()
    st.stop()

# ---------------- UI ----------------
st.set_page_config(page_title="GridSense AI", layout="wide")

st.title("⚡ GridSense AI")
st.caption("Smart City Risk Intelligence Platform")

uploaded_file = st.file_uploader("Upload smart meter data", type=["csv"])

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    # ---------------- ML MODEL ----------------
    model = IsolationForest(contamination=0.05, random_state=42)
    df['anomaly'] = model.fit_predict(df[['consumption']])

    # ---------------- SIMULATED LOCATION ----------------
    np.random.seed(42)
    df['lat'] = 17.385 + np.random.uniform(-0.02, 0.02, len(df))
    df['lon'] = 78.4867 + np.random.uniform(-0.02, 0.02, len(df))

    # ---------------- FILTER ----------------
    zone = st.sidebar.selectbox("Select Zone", df['zone'].unique())
    filtered_df = df[df['zone'] == zone]

    # ---------------- KPIs ----------------
    col1, col2, col3 = st.columns(3)

    col1.metric("Records", len(filtered_df))
    col2.metric("Anomalies", (filtered_df['anomaly'] == -1).sum())
    col3.metric("Normal", (filtered_df['anomaly'] == 1).sum())

    # ---------------- REAL-TIME SIMULATION ----------------
    st.subheader("⏱️ Live Data Simulation")

    placeholder = st.empty()

    for i in range(min(50, len(filtered_df))):
        latest = filtered_df.iloc[i]

        with placeholder.container():
            st.write(f"Time: {latest['time']}")
            st.write(f"Consumption: {latest['consumption']}")

            if latest['anomaly'] == -1:
                st.error("🚨 Abnormal usage detected")
            else:
                st.success("✅ Normal")

        time.sleep(0.2)

    # ---------------- CHART ----------------
    st.subheader(f"📈 Zone {zone} Consumption")
    st.line_chart(filtered_df.set_index("time")["consumption"])

    # ---------------- MAP ----------------
    st.subheader("🗺️ Risk Map")

    map_df = filtered_df.copy()
    st.map(map_df.rename(columns={"lat": "latitude", "lon": "longitude"}))

    # ---------------- ALERT ----------------
    anomalies = filtered_df[filtered_df['anomaly'] == -1]

    if len(anomalies) > 0:
        st.error("🚨 ALERT: Multiple anomalies detected!")
    else:
        st.success("✅ System stable")

    # ---------------- TABLE ----------------
    st.subheader("🚨 Anomaly Data")
    st.dataframe(anomalies)

    # ---------------- DOWNLOAD ----------------
    st.download_button(
        "Download Report",
        filtered_df.to_csv(index=False),
        "report.csv",
        "text/csv"
    )

else:
    st.info("Upload data to begin")
