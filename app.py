
import pickle
import streamlit as st
import pandas as pd

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(page_title="Customer Churn Prediction", layout="wide")

# -----------------------------
# Custom CSS Styling
# -----------------------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #141E30, #243B55);
}

h1 {
    color: white;
    text-align: center;
}

label {
    color: white !important;
}

.stButton>button {
    background-color: #ff4b4b;
    color: white;
    font-size: 18px;
    border-radius: 10px;
    padding: 10px 25px;
    border: none;
}

.stButton>button:hover {
    background-color: #ff1e1e;
}

[data-testid="stSidebar"] {
    background-color: #0f2027;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Load model
# -----------------------------
model = pickle.load(open("churn_model.pkl","rb"))

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("Customer Churn Prediction")

    st.image(
        "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
        width=236
    )

    st.write(
        "Fill the customer information and predict whether the customer will churn."
    )

# -----------------------------
# Title
# -----------------------------
st.title("📊 Telco Customer Churn Prediction")

st.markdown("""
<div style="
background-color:white;
padding:15px;
border-radius:10px;
text-align:center;
font-size:18px;">
Enter customer details below to predict churn.
</div>
""", unsafe_allow_html=True)

st.write("")

# -----------------------------
# Input Columns
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:

    customerID = st.text_input("Customer ID")

    gender = st.selectbox("Gender",["Male","Female"])

    SeniorCitizen = st.selectbox("Senior Citizen",[0,1])

    Partner = st.selectbox("Partner",["Yes","No"])

    Dependents = st.selectbox("Dependents",["Yes","No"])

    tenure = st.slider("Tenure (months)",0,72,12)

with col2:

    PhoneService = st.selectbox("Phone Service",["Yes","No"])

    MultipleLines = st.selectbox(
        "Multiple Lines",
        ["Yes","No","No phone service"]
    )

    InternetService = st.selectbox(
        "Internet Service",
        ["DSL","Fiber optic","No"]
    )

    OnlineSecurity = st.selectbox(
        "Online Security",
        ["Yes","No","No internet service"]
    )

    OnlineBackup = st.selectbox(
        "Online Backup",
        ["Yes","No","No internet service"]
    )

    DeviceProtection = st.selectbox(
        "Device Protection",
        ["Yes","No","No internet service"]
    )

with col3:

    TechSupport = st.selectbox(
        "Tech Support",
        ["Yes","No","No internet service"]
    )

    StreamingTV = st.selectbox(
        "Streaming TV",
        ["Yes","No","No internet service"]
    )

    StreamingMovies = st.selectbox(
        "Streaming Movies",
        ["Yes","No","No internet service"]
    )

    Contract = st.selectbox(
        "Contract",
        ["Month-to-month","One year","Two year"]
    )

    PaperlessBilling = st.selectbox(
        "Paperless Billing",
        ["Yes","No"]
    )

    PaymentMethod = st.selectbox(
        "Payment Method",
        [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
        ]
    )

MonthlyCharges = st.number_input("Monthly Charges",0.0)

TotalCharges = st.number_input("Total Charges",0.0)

# -----------------------------
# Encoding
# -----------------------------
def yes_no(x):
    return 1 if x=="Yes" else 0

gender = 1 if gender=="Male" else 0
Partner = yes_no(Partner)
Dependents = yes_no(Dependents)
PhoneService = yes_no(PhoneService)
PaperlessBilling = yes_no(PaperlessBilling)

MultipleLines_map = {"No":0,"Yes":1,"No phone service":2}
Internet_map = {"DSL":0,"Fiber optic":1,"No":2}
YN_internet = {"No":0,"Yes":1,"No internet service":2}

Contract_map = {"Month-to-month":0,"One year":1,"Two year":2}

Payment_map = {
    "Electronic check":0,
    "Mailed check":1,
    "Bank transfer (automatic)":2,
    "Credit card (automatic)":3
}

# -----------------------------
# Create DataFrame
# -----------------------------
input_df = pd.DataFrame([{
    "customerID":customerID,
    "gender":gender,
    "SeniorCitizen":SeniorCitizen,
    "Partner":Partner,
    "Dependents":Dependents,
    "tenure":tenure,
    "PhoneService":PhoneService,
    "MultipleLines":MultipleLines_map[MultipleLines],
    "InternetService":Internet_map[InternetService],
    "OnlineSecurity":YN_internet[OnlineSecurity],
    "OnlineBackup":YN_internet[OnlineBackup],
    "DeviceProtection":YN_internet[DeviceProtection],
    "TechSupport":YN_internet[TechSupport],
    "StreamingTV":YN_internet[StreamingTV],
    "StreamingMovies":YN_internet[StreamingMovies],
    "Contract":Contract_map[Contract],
    "PaperlessBilling":PaperlessBilling,
    "PaymentMethod":Payment_map[PaymentMethod],
    "MonthlyCharges":MonthlyCharges,
    "TotalCharges":TotalCharges
}])

# -----------------------------
# Button Style (Put once)
# -----------------------------
st.markdown("""
<style>
div.stButton > button:first-child {
    display: block;
    margin: auto;
    background-color: #ff4b4b;
    color: white;
    font-size: 18px;
    border-radius: 12px;
    padding: 12px 40px;
    border:none;
}

div.stButton > button:hover {
    background-color: #ff1e1e;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# Prediction Button
# -----------------------------
st.write("")
predict_button = st.button("🔍 Predict Churn")


# -----------------------------
# Result
# -----------------------------
if predict_button:

    prediction = model.predict(input_df)[0]

    if prediction == 1:

        st.markdown("""
        <div style="
        background-color:#ff4b4b;
        padding:20px;
        border-radius:10px;
        text-align:center;
        font-size:24px;
        color:white;
        font-weight:bold;">
        ⚠️ Customer is Likely to Churn
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div style="
        background-color:#00c853;
        padding:20px;
        border-radius:10px;
        text-align:center;
        font-size:24px;
        color:white;
        font-weight:bold;">
        ✅ Customer is Likely to Stay
        </div>
        """, unsafe_allow_html=True)
