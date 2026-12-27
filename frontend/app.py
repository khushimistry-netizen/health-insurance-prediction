
import streamlit as st
import requests

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(

    page_title="Health Insurance Prediction",

    page_icon="🏥",

    layout="centered"

)


# --------------------------------
# 2. APPLICATION TITLE
# --------------------------------

st.title("🏥 Health Insurance Premium Prediction")

st.write(
    "Enter customer details to predict the estimated "
    "health insurance premium using Machine Learning."
)


# --------------------------------
# 3. API URL
# --------------------------------

API_URL = "http://127.0.0.1:8000/predict"


# --------------------------------
# 4. CUSTOMER INPUT FORM
# --------------------------------

st.subheader("Customer Information")

with st.form("insurance_form"):

    customer_name = st.text_input(
        "Customer Name"
    )

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=100,
        value=30
    )

    weight = st.number_input(
        "Weight (KG)",
        min_value=1.0,
        max_value=300.0,
        value=75.0
    )

    bmi = st.number_input(
        "BMI",
        min_value=1.0,
        max_value=100.0,
        value=24.5
    )

    insurance_cover = st.number_input(
        "Insurance Cover (Lakhs)",
        min_value=0.1,
        value=10.0
    )

    policy_term = st.number_input(
        "Policy Term (Years)",
        min_value=1,
        value=5
    )

    submit = st.form_submit_button(
        "Predict Insurance Premium"
    )


# --------------------------------
# 5. CALL FASTAPI
# --------------------------------

if submit:

    if not customer_name.strip():

        st.error("Please enter customer name.")

    else:

        input_data = {

            "customer_name": customer_name,

            "age": age,

            "weight_kg": weight,

            "bmi": bmi,

            "insurance_cover_lakh": insurance_cover,

            "policy_term_years": policy_term

        }

        try:

            with st.spinner("Predicting premium..."):

                response = requests.post(

                    API_URL,

                    json=input_data,

                    timeout=30

                )

            if response.status_code == 200:

                result = response.json()

                premium = result["predicted_premium_inr"]

                st.success("Prediction completed successfully!")

                st.subheader("Prediction Result")

                st.metric(

                    label="Estimated Insurance Premium",

                    value=f"₹ {premium:,.2f}"

                )

                st.write(
                    f"Customer Name: {result['customer_name']}"
                )

                st.info(
                    "This is an estimated ML prediction, "
                    "not an actual insurance quotation."
                )

            else:

                st.error(
                    f"API Error: {response.text}"
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "Cannot connect to FastAPI. "
                "Please start the backend server first."
            )

        except requests.exceptions.RequestException as e:

            st.error(f"Request failed: {e}")
