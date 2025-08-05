# pages/2_Add_Crime_Report.py
import streamlit as st
import pandas as pd
import os

DATA_PATH = "data/crime_data.csv"

st.title("📄 Add Crime Report")
st.markdown("Enter the details below to register a new crime report.")

# Input form
with st.form("crime_form"):
    case_id = st.text_input("Case ID")
    crime_type = st.selectbox("Type of Crime", ["Theft", "Murder", "Assault", "Cybercrime", "Other"])
    location = st.text_input("Location")
    date = st.date_input("Date of Crime")
    description = st.text_area("Crime Description")
    submitted = st.form_submit_button("Submit")

if submitted:
    new_data = pd.DataFrame([[case_id, crime_type, location, date, description]],
                            columns=["Case ID", "Type", "Location", "Date", "Description"])
    if os.path.exists(DATA_PATH):
        existing_data = pd.read_csv(DATA_PATH)
        updated_data = pd.concat([existing_data, new_data], ignore_index=True)
    else:
        updated_data = new_data
    updated_data.to_csv(DATA_PATH, index=False)
    st.success("Crime report added successfully!")

