import streamlit as st 
import pandas as pd
import joblib
import os

# Page Configration
st.set_page_config(
    page_title="Used Car Price Prediction",
    page_icon="🚗",
    layout="wide"
)

# Load Model
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "used_car_price_model.pkl"
)

model = joblib.load(MODEL_PATH)

# Application Title
st.title("🚗 Used Car Price Prediction")

st.write(
    "An AI-powered application that predicts "
    "the estimated price of used cars."
)

st.header("Enter Car Details")
st.write("Please provide the car specifications below.")

# Numerical Features
car_age = st.number_input(
    "Car Age (Years)",
    min_value=0,
    max_value=112,
    value=5
)

odometer = st.number_input(
    "Odometer (Miles)",
    min_value=0,
    max_value=999999,
    value=60000
)

# Categorical Features
manufacturers = [
    "ford", "volkswagen", "rover", "cadillac",
    "dodge", "kia", "toyota", "mercedes-benz",
    "infiniti", "chevrolet", "tesla", "mini",
    "subaru", "nissan", "honda", "porsche",
    "bmw", "acura", "lexus", "hyundai",
    "lincoln", "audi", "ram", "gmc",
    "ferrari", "jaguar", "mazda", "buick",
    "volvo", "mercury", "mitsubishi", "jeep",
    "chrysler", "aston-martin", "pontiac", "datsun",
    "fiat", "alfa-romeo", "saturn", "harley-davidson",
    "morgan", "land rover", "Other", "Unknown"
]

manufacturer = st.selectbox(
    "Manufacturer",
    manufacturers
)

condition = st.selectbox(
    "Condition",
    ["excellent", "good", "like new", "fair", "salvage", "Unknown"]
)

cylinders = st.selectbox(
    "Cylinders",
    ["4 cylinders", "6 cylinders", "8 cylinders", "10 cylinders", "12 cylinders", "other", "Unknown"]
)

fuel = st.selectbox(
    "Fuel",
    ["gas", "diesel", "electric", "hybrid", "other"]
)

transmission = st.selectbox(
    "Transmission",
    ["automatic", "manual", "other"]
)

drive = st.selectbox(
    "Drive",
    ["fwd", "rwd", "4wd", "Unknown"]
)

car_type = st.selectbox(
    "Car Type",
    ["sedan", "SUV", "pickup", "truck", "coupe", "hatchback", "van", "other"]
)

# Create Input DataFrame
input_data = pd.DataFrame({
    "car_age": [car_age],
    "odometer": [odometer],
    "manufacturer": [manufacturer],
    "condition": [condition],
    "cylinders": [cylinders],
    "fuel": [fuel],
    "transmission": [transmission],
    "drive": [drive],
    "type": [car_type]
})

st.subheader("Car Details Preview")

st.dataframe(input_data)

# Prediction Button
if st.button("Predict Car Price"):

    predicted_price = model.predict(input_data)

    st.success(
        f"Estimated Car Price: ${predicted_price[0]:,.2f}"
    )

st.divider()

st.markdown(
    "<center style='color:#64748b;'>"
    "Used Car Price Prediction AI"
    "<br>Developed by Eng. Amr Mahmoud"
    "</center>",
    unsafe_allow_html=True
)
