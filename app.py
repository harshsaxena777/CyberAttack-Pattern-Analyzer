import streamlit as st

st.title("🔐 CyberAttack Pattern Analyzer")

failed_logins = st.number_input("Failed Login Attempts", 0)
ip_requests = st.number_input("Requests from Single IP", 0)

if st.button("Analyze Threat"):
    if failed_logins > 10 or ip_requests > 1000:
        st.error("High Attack Risk Detected")
    else:
        st.success("Network Activity Normal")