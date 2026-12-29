from pathlib import Path
import streamlit as st
import pandas as pd

# Project folder location
BASE_DIR = Path(__file__).resolve().parent

# CSV file location
DATA_PATH = BASE_DIR / ("Crop_recommendation (3) - Copy.csv")

# Check whether CSV exists
if not DATA_PATH.exists():
    st.error("Crop_recommendation.csv file not found!")
    st.write("Please place the CSV file inside the Crop Recommendation System folder.")
    st.stop()

# Read dataset
df = pd.read_csv(DATA_PATH)

# Streamlit application
st.title("🌱 Crop Recommendation System")

st.success("Dataset loaded successfully!")

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Dataset Information")
st.write("Total Rows:", len(df))
st.write("Total Columns:", len(df.columns))

st.subheader("Available Crops")
st.write(df["label"].unique())
