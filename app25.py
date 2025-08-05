# crime_investigation_app/app.py
import streamlit as st

st.set_page_config(page_title="Crime Scene Investigation", page_icon="🕵", layout="wide")

st.title("🕵 Crime Scene Investigation App")
st.markdown("""
Welcome to the *Crime Scene Investigation* tool. Use the sidebar to navigate:
- Add a new crime report
- Upload and manage forensic evidence
- Analyze crime data
""")
