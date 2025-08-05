# pages/4_Crime_Analysis.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.title("📊 Crime Data Analysis")
DATA_PATH = "data/crime_data.csv"

if os.path.exists(DATA_PATH):
    df = pd.read_csv(DATA_PATH)
    st.subheader("Crime Type Distribution")
    fig, ax = plt.subplots()
    df["Type"].value_counts().plot(kind='bar', ax=ax)
    st.pyplot(fig)

    st.subheader("Crime Location Distribution")
    fig, ax = plt.subplots()
    df["Location"].value_counts().head(10).plot(kind='barh', ax=ax)
    st.pyplot(fig)
else:
    st.warning("No crime data found. Please add crime reports first.")

