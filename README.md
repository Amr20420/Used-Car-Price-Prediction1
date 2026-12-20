# 🚗 Used Car Price Prediction

## Project Overview
An end-to-end Machine Learning project that predicts the estimated prices of used cars based on their specifications.

The project uses a Random Forest Regressor integrated into a Scikit-learn Pipeline and deployed through a Streamlit web application.

## Dataset
- **Source:** [Craigslist Cars & Trucks Dataset](https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data)
- **Cleaned Records:** 285,092
- **Target Variable:** `price`

## Features
The model uses the following nine features:
- Car Age
- Odometer
- Manufacturer
- Condition
- Cylinders
- Fuel
- Transmission
- Drive
- Vehicle Type

## Machine Learning
Several regression algorithms were trained and evaluated.

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear Regression | 8,174.32 | 15,635.51 | 0.4117 |
| Polynomial Regression | 7,511.92 | 14,771.76 | 0.4749 |
| Ridge Regression | 8,174.60 | 15,637.92 | 0.4115 |
| Lasso Regression | 8,170.49 | 15,640.90 | 0.4113 |
| Decision Tree | 4,970.55 | 10,307.13 | 0.7444 |
| **Random Forest** | **3,926.55** | **8,528.67** | **0.8250** |
| XGBoost | 4,903.72 | 9,930.95 | 0.7627 |

### Best Model
Random Forest Regressor

- MAE: 3,926.55
- RMSE: 8,528.67
- R² Score: 0.8250

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Streamlit
- Joblib

## Project Structure
```text
Used-Car-Price-Prediction/
├── app/
│   └── app.py
├── models/
│   └── used_car_price_model.pkl
├── notebooks/
│   └── Used_Car_Price_Prediction.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app/app.py
```


## Author
**Eng. Amr Mahmoud**  
Mechatronics Engineer

