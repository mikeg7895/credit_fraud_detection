import streamlit as st
import settings
import requests

st.title("Credit Fraud Detection")
st.write("This is the frontend for the Credit Fraud Detection application.")

with st.form("fraud_form"):
    
    merchant = st.text_input("Merchant", "Walmart Supercenter")
    category = st.text_input("Category", "shopping_pos")
    amt = st.number_input("Amount", value=58.75, min_value=0.0)
    gender = st.selectbox("Gender", ["M", "F"], index=1)
    city_pop = st.number_input("City Population", value=120345, min_value=0)
    job = st.text_input("Job", "Nurse")
    unix_time = st.number_input("Unix Time", value=1706532100, min_value=0)
    hour = st.number_input("Hour", value=14, min_value=0, max_value=23)
    dayofweek = st.number_input("Day of Week", value=2, min_value=0, max_value=6)
    month = st.number_input("Month", value=2, min_value=1, max_value=12)
    is_weekend = st.selectbox("Is Weekend?", [0, 1], index=0)
    distance = st.number_input("Distance", value=3.4, min_value=0.0)
    age = st.number_input("Age", value=29, min_value=0)

    submitted = st.form_submit_button("Predict Fraud")

API_URL = settings.API_URL

if submitted:
    payload = {
        "merchant": merchant,
        "category": category,
        "amt": amt,
        "gender": gender,
        "city_pop": city_pop,
        "job": job,
        "unix_time": unix_time,
        "hour": hour,
        "dayofweek": dayofweek,
        "month": month,
        "is_weekend": is_weekend,
        "distance": distance,
        "age": age
    }

    with st.spinner("Obteniendo predicción..."):
        try:
            response = requests.post(API_URL + "predict", json=payload)
            if response.status_code == 200:
                result = response.json()
                prediction = result.get("prediction")
                if prediction == 1:
                    st.error("¡Alert, fraud detected!")
                else:
                    st.success("Legitimate transaction.")
            else:
                st.error(f"Server error: {response.text}")
        except Exception as e:
            st.error(f"Error connecting to the API: {e}")