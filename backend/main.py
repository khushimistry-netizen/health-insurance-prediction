
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import joblib
import pandas as pd
from pathlib import Path
import sys

# --------------------------------
# 1. CREATE FASTAPI APPLICATION
# --------------------------------

app = FastAPI(
    title="Health Insurance Premium Prediction API",
    description="ML model for predicting insurance premiums",
    version="1.0"
)


# --------------------------------
# 2. LOAD TRAINED MODEL
# --------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from ml.preprocessing import create_features

MODEL_PATH = PROJECT_ROOT / "models" / "insurance_model.pkl"

if not MODEL_PATH.exists():

    raise FileNotFoundError(
        f"Model not found at: {MODEL_PATH}. "
        "Run train_model.py first."
    )

artifact = joblib.load(MODEL_PATH)
model = artifact["model"] if isinstance(artifact, dict) else artifact

print("ML Model loaded successfully!")


# --------------------------------
# 3. DEFINE INPUT SCHEMA
# --------------------------------

class InsuranceInput(BaseModel):

    customer_name: str = Field(min_length=1, max_length=100)

    age: int = Field(gt=0, le=100)

    weight_kg: float = Field(gt=0, le=300)

    bmi: float = Field(gt=0, le=100)

    insurance_cover_lakh: float = Field(gt=0)

    policy_term_years: int = Field(gt=0)


# --------------------------------
# 4. HOME ROUTE
# --------------------------------

@app.get("/")
def home():

    return {
        "message": "Health Insurance Prediction API is running"
    }


# --------------------------------
# 5. HEALTH CHECK
# --------------------------------

@app.get("/health")
def health():

    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


# --------------------------------
# 6. PREDICTION API
# --------------------------------

@app.post("/predict")
def predict_premium(data: InsuranceInput):

    try:

        input_data = pd.DataFrame([{

            "age": data.age,

            "weight_kg": data.weight_kg,

            "bmi": data.bmi,

            "insurance_cover_lakh": data.insurance_cover_lakh,

            "policy_term_years": data.policy_term_years

        }])

        input_features = create_features(input_data)

        prediction = model.predict(input_features)[0]

        prediction = max(0, float(prediction))

        return {

            "customer_name": data.customer_name,

            "predicted_premium_inr": round(prediction, 2),

            "currency": "INR",

            "message": "Premium predicted successfully"

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
