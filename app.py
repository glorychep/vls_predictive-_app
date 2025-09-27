
import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("vl_model_useful_features.pkl")

st.title("🧪 Viral Load Suppression Prediction")

st.write("Enter patient details below to predict viral load suppression:")

# Inputs
age = st.number_input("Age", 0, 120, 30)
gender = st.selectbox("Gender", ["Male", "Female"])
current_regimen = st.selectbox("Current Regimen", ["TDF+3TC+DTG", "AZT+3TC+NVP", "TDF+3TC+EFV"])
last_vl_result_clean = st.number_input("Last VL Result Clean", 0, 100000, 1000)

if st.button("Predict"):
    # Adjust column names to match your training dataset
    input_df = pd.DataFrame({
        "age": [age],
        "gender": [gender],
        "Current Regimen": [current_regimen],
        "Last VL Result Clean": [last_vl_result_clean]
    })

    prediction = model.predict(input_df)[0]
    st.success(f"Prediction: {'Suppressed' if prediction==1 else 'Not Suppressed'}")
