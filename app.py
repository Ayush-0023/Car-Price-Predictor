import streamlit as st
import pandas as pd
import pickle

# Page configuration
st.set_page_config(
    page_title="Car Price Predictor",
    page_icon="🚗",
    layout="centered"
)

# Load cleaned data
car = pd.read_csv("Cleaned Car.csv")

# Load trained model
pipe = pickle.load(open("LinearRegressionModel.pkl", "rb"))

# Title
st.title("🚗 Car Price Predictor")
st.write("Enter the details below to estimate the car price.")

# Dropdowns
companies = sorted(car["company"].unique())

company = st.selectbox(
    "Select Company",
    companies
)

car_models = sorted(
    car[car["company"] == company]["name"].unique()
)

name = st.selectbox(
    "Select Model",
    car_models
)

year = st.selectbox(
    "Year of Purchase",
    sorted(car["year"].unique(), reverse=True)
)

fuel_type = st.selectbox(
    "Fuel Type",
    sorted(car["fuel_type"].unique())
)

kms_driven = st.number_input(
    "Kilometers Driven",
    min_value=0,
    value=10000,
    step=1000
)

# Prediction button
if st.button("Predict Price"):

    input_df = pd.DataFrame(
        {
            "name": [name],
            "company": [company],
            "year": [year],
            "kms_driven": [kms_driven],
            "fuel_type": [fuel_type]
        }
    )

    prediction = pipe.predict(input_df)[0]

    st.success(
        f"Estimated Car Price: ₹ {prediction:,.0f}"
    )