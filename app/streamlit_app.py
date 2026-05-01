# app/streamlit_app.py
import streamlit as st
import joblib
import pandas as pd

# Load model
pipeline = joblib.load('model/car_price_model.joblib')

st.title('🚗 Ford Car Price Predictor')
st.markdown('---')

# Input fields
col1, col2 = st.columns(2)

with col1:
    model = st.selectbox('Car Model', [
        'Fiesta', 'Focus', 'Puma', 'Kuga', 'EcoSport',
        'C-MAX', 'Mondeo', 'Ka+', 'Tourneo Custom', 'S-MAX',
        'B-MAX', 'Edge', 'Tourneo Connect', 'Grand C-MAX',
        'KA', 'Galaxy', 'Mustang', 'Fusion', 'Ranger'
    ])
    year         = st.number_input('Year',        min_value=1995, max_value=2025, value=2019)
    transmission = st.selectbox('Transmission',  ['Manual', 'Automatic', 'Semi-Auto'])
    mileage      = st.number_input('Mileage',     min_value=0,    max_value=300000, value=15000)

with col2:
    fuelType   = st.selectbox('Fuel Type',   ['Petrol', 'Diesel', 'Hybrid', 'Electric', 'Other'])
    tax        = st.number_input('Tax (£)',   min_value=0,   max_value=600,    value=150)
    mpg        = st.number_input('MPG',       min_value=0.0, max_value=150.0,  value=50.0)
    engineSize = st.number_input('Engine Size', min_value=0.0, max_value=6.0, value=1.0)

st.markdown('---')

# Predict button
if st.button('🔍 Predict Price', use_container_width=True):
    user_df = pd.DataFrame([{
        'model'        : model.strip(),
        'year'         : year,
        'transmission' : transmission.strip(),
        'mileage'      : mileage,
        'fuelType'     : fuelType.strip(),
        'tax'          : tax,
        'mpg'          : mpg,
        'engineSize'   : engineSize
    }])

    predicted_price = float(pipeline.predict(user_df)[0])

    # Result
    st.success(f'### Predicted Price: £{round(predicted_price, 2):,}')