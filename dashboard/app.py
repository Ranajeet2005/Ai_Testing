import streamlit as st
import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from automation.test_runner import run_test
from ai_model.anomaly_detector import detect_anomaly

st.title("AI Auto Testing Tool")

if st.button("Run Test"):
    data = run_test()
    result = detect_anomaly(data)

    st.write("Test Data:", data)
    st.success(result)
    
