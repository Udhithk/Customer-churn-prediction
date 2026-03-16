import streamlit as st
import pandas as pd
import pickle

# Load model
model = pickle.load(open("models/churn_model.pkl","rb"))

st.title("📊 Customer Churn Prediction Dashboard")

st.write("Enter customer information to predict whether the customer will churn.")

st.subheader("Model Performance")

st.write("Random Forest Accuracy: **79.7%**")

st.subheader("Important Features Influencing Churn")

st.image("images/feature_importance.png")

st.subheader("Exploratory Data Analysis")

st.image("images/contract_vs_churn.png")
st.image("images/internet_service_vs_churn.png")
st.image("images/monthly_charges_vs_churn.png")
st.image("images/tenure_vs_churn.png")


# -----------------------------
# User Inputs
# -----------------------------

tenure = st.slider("Customer Tenure (months)", 0, 72)

monthly_charges = st.slider("Monthly Charges ($)", 0, 120)

senior = st.selectbox("Senior Citizen", ["No","Yes"])
senior = 1 if senior == "Yes" else 0

partner = st.selectbox("Has Partner", ["No","Yes"])
partner = 1 if partner == "Yes" else 0

dependents = st.selectbox("Has Dependents", ["No","Yes"])
dependents = 1 if dependents == "Yes" else 0

phone_service = st.selectbox("Phone Service", ["No","Yes"])
phone_service = 1 if phone_service == "Yes" else 0

paperless = st.selectbox("Paperless Billing", ["No","Yes"])
paperless = 1 if paperless == "Yes" else 0


contract_type = st.selectbox(
    "Contract Type",
    ["Month-to-month", "One year", "Two year"]
)

if contract_type == "Month-to-month":
    contract = 0
elif contract_type == "One year":
    contract = 1
else:
    contract = 2


internet_service = st.selectbox(
    "Internet Service",
    ["DSL", "Fiber optic", "No internet"]
)

if internet_service == "DSL":
    internet = 0
elif internet_service == "Fiber optic":
    internet = 1
else:
    internet = 2


# -----------------------------
# Prediction
# -----------------------------

if st.button("Predict Churn"):

    input_data = pd.DataFrame([[
        senior,
        partner,
        dependents,
        tenure,
        phone_service,
        0,
        internet,
        0,0,0,0,0,0,0,
        contract,
        paperless,
        0,
        monthly_charges,
        monthly_charges * tenure
    ]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ Customer is likely to churn")
    else:
        st.success("✅ Customer is likely to stay")