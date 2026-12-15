import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Sentinel Guard", layout="centered")
st.title("Sentinel Guard")
st.write("AI-Based Network & Transaction Anomaly Monitor")

entity = st.text_input("Account / Endpoint ID", value="NODE-704")
risk_score = st.slider("Threat / Anomaly Risk Score (%)", min_value=0, max_value=100, value=78)
failed_attempts = st.number_input("Failed Access / Auth Attempts", min_value=0, value=6, step=1)

if st.button("Run Security Scan"):
    st.caption(f"Scanned at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    if risk_score >= 70 or failed_attempts >= 5:
        st.error(f"High Threat Alert: Suspicious activity detected on {entity} (Risk: {risk_score}%).")
    elif risk_score >= 40:
        st.warning(f"Moderate Risk: Unusual pattern observed on {entity} (Risk: {risk_score}%).")
    else:
        st.success(f"Safe: No critical anomalies detected on {entity} (Risk: {risk_score}%).")
