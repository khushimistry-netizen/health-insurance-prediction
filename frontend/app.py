import html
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
# 2. CUSTOM AESTHETIC STYLING
# --------------------------------

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', 'Segoe UI', sans-serif;
        }

        /* Soft pastel gradient canvas */
        .stApp {
            background:
                radial-gradient(circle at 12% 18%, rgba(20, 184, 166, 0.14), transparent 42%),
                radial-gradient(circle at 88% 12%, rgba(99, 102, 241, 0.12), transparent 40%),
                radial-gradient(circle at 50% 92%, rgba(244, 114, 182, 0.08), transparent 45%),
                linear-gradient(160deg, #f3faf9 0%, #eef4fb 55%, #faf6f3 100%);
            color: #16302f;
        }

        /* Hide default Streamlit header/footer clutter */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {
            background: transparent;
        }

        .block-container {
            max-width: 760px;
            padding-top: 2.2rem;
            padding-bottom: 2.5rem;
        }

        /* Hero banner */
        .hero-card {
            background: linear-gradient(135deg, #0f766e 0%, #0d9488 48%, #2563eb 100%);
            padding: 2rem 2.2rem;
            border-radius: 22px;
            color: #ffffff;
            box-shadow: 0 18px 40px -16px rgba(15, 118, 110, 0.45);
            margin-bottom: 1.5rem;
            position: relative;
            overflow: hidden;
        }

        .hero-card::after {
            content: "";
            position: absolute;
            top: -40px;
            right: -40px;
            width: 180px;
            height: 180px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.12);
        }

        .hero-badge {
            display: inline-block;
            background: rgba(255, 255, 255, 0.18);
            border: 1px solid rgba(255, 255, 255, 0.28);
            padding: 0.28rem 0.78rem;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 600;
            letter-spacing: 0.04em;
            text-transform: uppercase;
            margin-bottom: 0.75rem;
        }

        .hero-title {
            font-size: 1.95rem;
            font-weight: 800;
            margin: 0 0 0.45rem 0;
            line-height: 1.2;
            letter-spacing: -0.02em;
        }

        .hero-subtitle {
            font-size: 0.96rem;
            margin: 0;
            opacity: 0.92;
            max-width: 560px;
            line-height: 1.5;
        }

        /* Section heading */
        .section-title {
            font-size: 1.05rem;
            font-weight: 700;
            color: #0f4c49;
            margin: 0 0 0.85rem 0;
            display: flex;
            align-items: center;
            gap: 0.45rem;
        }

        /* Form card */
        div[data-testid="stForm"] {
            background: rgba(255, 255, 255, 0.92);
            border: 1px solid rgba(15, 118, 110, 0.14);
            border-radius: 20px;
            padding: 1.6rem 1.75rem 1.4rem 1.75rem;
            box-shadow: 0 12px 32px -18px rgba(15, 23, 42, 0.18);
            backdrop-filter: blur(8px);
        }

        /* Labels */
        div[data-testid="stForm"] label p {
            color: #1e4240 !important;
            font-weight: 600 !important;
            font-size: 0.88rem !important;
        }

        /* Text & number inputs */
        div[data-testid="stForm"] input {
            background-color: #f6fbfa !important;
            color: #0f2e2d !important;
            border-radius: 10px !important;
        }

        div[data-baseweb="input"] {
            border: 1.5px solid #cfe3e0 !important;
            border-radius: 12px !important;
            background-color: #f6fbfa !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }

        div[data-baseweb="input"]:focus-within {
            border-color: #0d9488 !important;
            box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.16) !important;
        }

        /* Primary submit button */
        div[data-testid="stFormSubmitButton"] > button {
            width: 100%;
            background: linear-gradient(135deg, #0d9488 0%, #0284c7 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            padding: 0.72rem 1.4rem !important;
            font-weight: 700 !important;
            font-size: 0.98rem !important;
            letter-spacing: 0.01em;
            box-shadow: 0 10px 22px -10px rgba(2, 132, 199, 0.55);
            transition: transform 0.15s ease, box-shadow 0.2s ease, filter 0.2s ease;
            margin-top: 0.5rem;
        }

        div[data-testid="stFormSubmitButton"] > button:hover {
            transform: translateY(-1px);
            filter: brightness(1.05);
            box-shadow: 0 14px 26px -10px rgba(13, 148, 136, 0.55);
        }

        div[data-testid="stFormSubmitButton"] > button:active {
            transform: translateY(0px);
        }

        /* Prediction result card */
        .result-card {
            background: linear-gradient(135deg, #ecfdf5 0%, #eff6ff 100%);
            border: 1.5px solid #99f6e4;
            border-radius: 20px;
            padding: 1.65rem 1.8rem;
            margin-top: 1.25rem;
            box-shadow: 0 14px 32px -18px rgba(15, 118, 110, 0.28);
            text-align: center;
        }

        .result-label {
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.07em;
            color: #0f766e;
            margin-bottom: 0.3rem;
        }

        .result-amount {
            font-size: 2.5rem;
            font-weight: 800;
            color: #0d4a47;
            letter-spacing: -0.02em;
            margin: 0.1rem 0 0.35rem 0;
        }

        .result-customer {
            font-size: 0.96rem;
            color: #335c5a;
            font-weight: 500;
            margin-bottom: 1rem;
        }

        .chip-row {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 0.5rem;
            margin-bottom: 0.9rem;
        }

        .chip {
            background: rgba(255, 255, 255, 0.88);
            border: 1px solid #cce7e3;
            color: #164e4a;
            padding: 0.32rem 0.72rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
        }

        .result-note {
            font-size: 0.8rem;
            color: #476c6a;
            margin: 0;
        }

        .app-footer {
            text-align: center;
            font-size: 0.78rem;
            color: #647c7a;
            margin-top: 1.6rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------
# 3. APPLICATION HEADER
# --------------------------------

st.markdown(
    """
    <div class="hero-card">
        <div class="hero-badge">ML Powered • FastAPI + Streamlit</div>
        <h1 class="hero-title">🏥 Health Insurance Premium Prediction</h1>
        <p class="hero-subtitle">
            Enter customer profile details below to get an instant, estimated
            annual health insurance premium powered by our trained Gradient Boosting model.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------
# 4. API URL
# --------------------------------

API_URL = "http://127.0.0.1:8000/predict"


# --------------------------------
# 5. CUSTOMER INPUT FORM
# --------------------------------

with st.form("insurance_form"):
    st.markdown(
        '<div class="section-title">📋 Customer Information</div>',
        unsafe_allow_html=True
    )

    customer_name = st.text_input(
        "Customer Name",
        placeholder="e.g., Khushi Mistry"
    )

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input(
            "Age (Years)",
            min_value=1,
            max_value=100,
            value=30
        )

        bmi = st.number_input(
            "BMI",
            min_value=1.0,
            max_value=100.0,
            value=24.5
        )

    with col2:
        weight = st.number_input(
            "Weight (KG)",
            min_value=1.0,
            max_value=300.0,
            value=75.0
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

    submit = st.form_submit_button("✨ Predict Insurance Premium")


# --------------------------------
# 6. CALL FASTAPI
# --------------------------------

if submit:

    if not customer_name.strip():

        st.error("Please enter customer name.")

    else:

        input_data = {
            "customer_name": customer_name.strip(),
            "age": age,
            "weight_kg": weight,
            "bmi": bmi,
            "insurance_cover_lakh": insurance_cover,
            "policy_term_years": policy_term
        }

        try:

            with st.spinner("Calculating estimated premium..."):

                response = requests.post(
                    API_URL,
                    json=input_data,
                    timeout=30
                )

            if response.status_code == 200:

                result = response.json()
                premium = result["predicted_premium_inr"]
                safe_name = html.escape(result["customer_name"])

                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">Estimated Insurance Premium</div>
                        <div class="result-amount">₹ {premium:,.2f}</div>
                        <div class="result-customer">Prepared for <strong>{safe_name}</strong></div>
                        <div class="chip-row">
                            <span class="chip">Age: {age} yrs</span>
                            <span class="chip">Weight: {weight:.1f} kg</span>
                            <span class="chip">BMI: {bmi:.1f}</span>
                            <span class="chip">Cover: ₹{insurance_cover:.1f}L</span>
                            <span class="chip">Term: {policy_term} yrs</span>
                        </div>
                        <p class="result-note">
                            This is an estimated ML prediction, not an actual insurance quotation.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                st.error(f"API Error: {response.text}")

        except requests.exceptions.ConnectionError:

            st.error(
                "Cannot connect to FastAPI. "
                "Please start the backend server first."
            )

        except requests.exceptions.RequestException as e:

            st.error(f"Request failed: {e}")

st.markdown(
    '<div class="app-footer">Health Insurance Premium Predictor • Built with Scikit-learn, FastAPI &amp; Streamlit</div>',
    unsafe_allow_html=True
)
