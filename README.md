# Health Insurance Premium Prediction

A machine learning project with a FastAPI backend and Streamlit frontend for predicting health insurance premiums (INR).

## Project Structure

```text
health_insurance_prediction/
├── dataset/
│   ├── insurance.csv
│   └── cleaned_insurance.csv
├── ml/
│   ├── __init__.py
│   ├── data_analysis.py
│   ├── preprocessing.py
│   └── train_model.py
├── backend/
│   ├── __init__.py
│   └── main.py
├── frontend/
│   └── app.py
├── models/
│   ├── insurance_model.pkl
│   └── model_comparison.csv
├── requirements.txt
└── README.md
```

## Setup

Run commands from inside the `health_insurance_prediction/` directory:

```powershell
cd health_insurance_prediction
pip install -r requirements.txt
```

## Usage

### 1. Train the model (optional — pre-trained model is included)
```powershell
python -m ml.train_model
```
This reads `dataset/insurance.csv`, writes `dataset/cleaned_insurance.csv`, and saves the trained model to `models/insurance_model.pkl` (plus `models/model_comparison.csv`).

### 2. Exploratory Data Analysis
```powershell
python ml\data_analysis.py
```

### 3. Start the FastAPI backend
```powershell
python -m uvicorn backend.main:app --reload --port 8000
```
- API root: http://127.0.0.1:8000
- Health check: http://127.0.0.1:8000/health
- Interactive docs: http://127.0.0.1:8000/docs

### 4. Start the Streamlit frontend (in a second terminal)
```powershell
python -m streamlit run frontend\app.py --server.headless true
```
- Web UI: http://localhost:8501
