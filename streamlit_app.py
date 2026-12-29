import streamlit as st
import pandas as pd
import joblib

st.title("🌱 Crop Recommendation System")
st.write("Enter soil and weather details to predict the best crop.")

model = joblib.load("model.joblib")

st.subheader("Enter the Details")

N = st.number_input("Nitrogen (N)", min_value=0.0)
P = st.number_input("Phosphorus (P)", min_value=0.0)
K = st.number_input("Potassium (K)", min_value=0.0)
temperature = st.number_input("Temperature")
humidity = st.number_input("Humidity")
ph = st.number_input("Soil pH")
rainfall = st.number_input("Rainfall")

if st.button("Predict Crop"):
    data = pd.DataFrame([{
        "N": N,
        "P": P,
        "K": K,
        "temperature": temperature,
        "humidity": humidity,
        "ph": ph,
        "rainfall": rainfall
    }])

    prediction = model.predict(data)

    st.success(f"Recommended Crop: {prediction[0]}")