import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.title("Insurance Premium Category Prediction")

st.markdown("Enter Your Details Below")

st.write("---")

# User Inputs
with st.sidebar:
    age=st.number_input("Age", min_value=1, max_value=120, value=30, step=1)
    weight=st.number_input("Weight (in Kg)", min_value=1.0, value=70.0, step=0.1)
    height=st.number_input("Height (in cm)", min_value=1.0, value=170.0, step=0.1)
    income_lpa=st.number_input("Income (in LPA)", min_value=0.1, value=5.0, step=0.1)
    smoker=st.selectbox("Are you a Smoker?", options=[True, False])
    city=st.text_input("City", value="Bangalore")
    occupation=st.selectbox("Occupation", options=['retired','freelancer','student','government_job','business_owner','unemployed','private_job'])

if st.button("Predict Premium Category"):
    user_data={
        "age":age,
        "weight":weight,
        "height":height,
        "income_lpa":income_lpa,
        "smoker":smoker,
        "city":city,
        "occupation":occupation
    }

    try:
        response=requests.post(API_URL, json=user_data)
        if response.status_code==200:
            result=response.json()
            st.success(f"Predicted Premium Category: {result['predicted_premium']}")
        else:
            st.error(f"API Error: {response.status_code} - {response.text}")
    except requests.exceptions.ConnectionError:
        st.error("Failed to connect to the API. Please ensure the backend server is running.")