# 🚗 Car Price Predictor

A Machine Learning web application that predicts the estimated resale price of a used car based on its specifications. The model is trained on real-world car listing data and deployed using **Streamlit** for an interactive user experience.

---

## 📌 Project Overview

Buying or selling a used car often involves estimating its fair market value. This project uses Machine Learning to predict the price of a car based on features such as:

- Car Company
- Car Model
- Year of Purchase
- Fuel Type
- Kilometers Driven

The application provides instant price predictions through a simple and user-friendly web interface.

---

## 🚀 Features

- Cleaned and preprocessed real-world car dataset
- Interactive Streamlit web application
- Dynamic company and model selection
- Machine Learning-based price prediction
- Easy-to-use interface
- Trained Linear Regression model

---

## 📂 Project Structure

```text
Car-Price-Predictor/
│
├── car-price-predictor.ipynb      # Data cleaning, preprocessing, model training
├── quikr_car.csv                  # Original dataset
├── Cleaned Car.csv                # Cleaned dataset
├── LinearRegressionModel.pkl      # Trained ML model
├── app.py                         # Streamlit web application
└── README.md
```

---

## 🛠️ Data Preprocessing

The raw dataset contained several inconsistencies and missing values. The following preprocessing steps were performed:

- Removed invalid year values
- Converted year column to integer format
- Removed records containing "Ask For Price"
- Converted price values into numerical format
- Cleaned and converted kilometers driven values
- Removed missing values
- Standardized car names
- Removed extreme outliers from the target variable
- Saved the cleaned dataset for model training

---

## 🤖 Model Building

### Input Features

- Name
- Company
- Year
- Kilometers Driven
- Fuel Type

### Target Variable

- Price

### Model Pipeline

The machine learning pipeline consists of:

1. One-Hot Encoding for categorical features
2. Column Transformer for preprocessing
3. Linear Regression model for prediction

---

## 📊 Technologies Used

- Python
- NumPy
- Pandas
- Scikit-Learn
- Streamlit
- Pickle

---

## 💻 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Car-Price-Predictor.git
```

### 2. Navigate to Project Directory

```bash
cd Car-Price-Predictor
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

---

## 🎯 How to Use

1. Select the car company.
2. Select the car model.
3. Choose the year of purchase.
4. Select the fuel type.
5. Enter kilometers driven.
6. Click **Predict Price**.
7. View the estimated resale price of the car.

---

## 📈 Machine Learning Workflow

```text
Raw Dataset
     │
     ▼
Data Cleaning
     │
     ▼
Feature Engineering
     │
     ▼
Train-Test Split
     │
     ▼
One-Hot Encoding
     │
     ▼
Linear Regression
     │
     ▼
Model Serialization (.pkl)
     │
     ▼
Streamlit Deployment
```

---

## 🔮 Future Improvements

- Add model performance comparison
- Improve UI/UX design
- Include additional car features for better predictions
- Add visual analytics and price trends

---

## 📸 Application Preview

The Streamlit application allows users to input car details and instantly receive an estimated resale price prediction.

---

## 👨‍💻 Author

####Ayush