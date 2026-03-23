# 📊 Customer Churn Prediction System

An end-to-end Machine Learning project that predicts telecom customer churn using a Random Forest model and provides real-time predictions through an interactive Streamlit dashboard.

---

## 🚀 Live Demo

👉 https://telco-churn-prediction-udhithk.streamlit.app  

---

## 📌 Project Overview

Customer churn is a major challenge in the telecom industry. This project aims to:

- Analyze customer behavior  
- Identify key churn factors  
- Predict whether a customer will leave the service  

The solution includes data analysis, machine learning modeling, and deployment as a web application.

---

## 📂 Project Structure

customer-churn-prediction
│
├── dashboard/          # Streamlit app
│   └── app.py
│
├── data/               # Dataset
│   └── churn.csv
│
├── images/             # EDA & feature importance charts
│   ├── churn_distribution.png
│   ├── contract_vs_churn.png
│   ├── internet_service_vs_churn.png
│   ├── monthly_charges_vs_churn.png
│   ├── tenure_vs_churn.png
│   └── feature_importance.png
│
├── models/             # Saved ML model
│   └── churn_model.pkl
│
├── notebooks/          # Jupyter notebooks (EDA & training)
│   └── eda.ipynb
│
├── src/                # Source code
│   ├── data_preprocessing.py
│   ├── train_model.py
│   └── predict.py
│
├── requirements.txt
└── README.md

---

## 📊 Dataset

- Telecom customer dataset  
- ~7,000+ customer records  
- 19 features including:
  - Customer demographics  
  - Service usage  
  - Billing information  

---

## 🔍 Exploratory Data Analysis (EDA)

Key insights discovered:

- Customers with month-to-month contracts churn the most  
- Higher monthly charges lead to higher churn  
- Customers with short tenure are more likely to leave  
- Fiber optic users show higher churn rates  

---

## 🤖 Machine Learning Model

- Model: Random Forest Classifier  
- Accuracy: ~79.7%  
- Features used: 19  

### Key Steps:
- Data preprocessing & encoding  
- Train-test split (80/20)  
- Model training  
- Evaluation  

---

## 📈 Feature Importance

Top factors influencing churn:

- Total Charges  
- Monthly Charges  
- Tenure  
- Contract Type  
- Payment Method  

---

## 🖥️ Streamlit Dashboard

An interactive dashboard built using Streamlit that allows:

- Input customer details  
- Predict churn instantly  
- View EDA insights  
- Understand feature importance  

---

## 🛠️ Tech Stack

- Programming: Python  
- Libraries: Pandas, NumPy, Matplotlib, Seaborn  
- Machine Learning: Scikit-learn  
- Visualization: Seaborn, Matplotlib  
- Web App: Streamlit  

---

## ⚙️ Installation & Setup

### 1. Clone the repository

git clone https://github.com/Udhithk/Customer-churn-prediction.git  
cd Customer-churn-prediction  

### 2. Install dependencies

pip install -r requirements.txt  

### 3. Run the Streamlit app

streamlit run dashboard/app.py  

---

## 📌 Results

- Achieved ~80% prediction accuracy  
- Successfully deployed as a live web application  
- Identified key churn drivers for business insights  

---

## 👨‍💻 Author

Udhith K  

GitHub: https://github.com/Udhithk  
LinkedIn: https://www.linkedin.com/in/udhith-k  

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
