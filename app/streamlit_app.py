# app/streamlit_app.py
import streamlit as st

st.title("AI-Driven Cybersecurity System")

st.write("Intrusion Detection & Malware Classification Demo")

uploaded_file = st.file_uploader("Upload network data or malware file")
if uploaded_file:
    st.success("File received. Processing...")
