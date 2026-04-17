import streamlit as st
import numpy as np
import pandas as pd
import joblib

# Load model
model = joblib.load("stress_model.pkl")

st.set_page_config(page_title="Stress Predictor", layout="centered")

st.title("🎓 Student Stress Level Predictor")

st.write("Enter student lifestyle details to predict stress level")

# Input fields
study = st.slider("Study Hours Per Day", 0.0, 10.0, 5.0)
extra = st.slider("Extracurricular Hours", 0.0, 5.0, 2.0)
sleep = st.slider("Sleep Hours", 0.0, 10.0, 7.0)
social = st.slider("Social Hours", 0.0, 6.0, 2.0)
physical = st.slider("Physical Activity Hours", 0.0, 10.0, 3.0)
gpa = st.slider("GPA", 2.0, 4.0, 3.0)

# Prediction
if st.button("Predict Stress Level"):

    input_data = np.array([[study, extra, sleep, social, physical, gpa]])

    prediction = model.predict(input_data)

    levels = {0: "Low", 1: "Moderate", 2: "High"}

    st.success(f"Predicted Stress Level: {levels[prediction[0]]}")