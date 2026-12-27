
from pathlib import Path
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split, GridSearchCV, KFold
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

try:
    from ml.preprocessing import create_features, clean_dataset, FEATURES
except ImportError:
    from preprocessing import create_features, clean_dataset, FEATURES

# --------------------------------
# 1. LOAD DATASET
# --------------------------------


BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "dataset" / "insurance.csv"
cleaned_path = BASE_DIR / "dataset" / "cleaned_insurance.csv"

if not file_path.exists():
    raise FileNotFoundError(f"Dataset not found at: {file_path}")

df = pd.read_csv(file_path)
df = clean_dataset(df)
df.to_csv(cleaned_path, index=False)

print("Dataset shape:", df.shape)
print("Missing values:\n", df.isnull().sum())

if len(df) < 10:
    raise ValueError("Not enough valid records for reliable training")

# --------------------------------
# 2. FEATURE ENGINEERING
# --------------------------------

X = create_features(df)
y = df["premium_inr"]

# --------------------------------
# 3. TRAIN TEST SPLIT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# --------------------------------
# 4. PREPROCESSING PIPELINE
# --------------------------------

preprocessor = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Transform target to improve training stability
# for models sensitive to large target magnitudes.
# Predictions are converted back to INR automatically.

def build_pipeline(model):
    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])

# --------------------------------
# 5. DEFINE MODELS
# --------------------------------

models = {
    "Linear Regression": {
        "model": LinearRegression(),
        "params": {}
    },

    "KNN Regressor": {
        "model": KNeighborsRegressor(),
        "params": {
            "model__n_neighbors": [3, 5, 7, 9],
            "model__weights": ["uniform", "distance"],
            "model__p": [1, 2]
        }
    },

    "Random Forest": {
        "model": RandomForestRegressor(
            random_state=42
        ),
        "params": {
            "model__n_estimators": [100, 200],
            "model__max_depth": [None, 5, 10],
            "model__min_samples_split": [2, 5]
        }
    },

    "Gradient Boosting": {
        "model": GradientBoostingRegressor(
            random_state=42
        ),
        "params": {
            "model__n_estimators": [100, 200],
            "model__learning_rate": [0.03, 0.1],
            "model__max_depth": [2, 3]
        }
    }
}

# --------------------------------
# 6. GRIDSEARCHCV
# --------------------------------

cv = KFold(
    n_splits=min(5, len(X_train)),
    shuffle=True,
    random_state=42
)

results = []
best_model = None
best_name = None
best_score = float("-inf")

for name, config in models.items():

    print(f"\nTraining {name}...")

    pipeline = build_pipeline(config["model"])

    grid = GridSearchCV(
        estimator=pipeline,
        param_grid=config["params"],
        scoring="neg_mean_absolute_error",
        cv=cv,
        n_jobs=-1
    )

    grid.fit(X_train, y_train)

    current_model = grid.best_estimator_

    # --------------------------------
    # 7. MODEL EVALUATION
    # --------------------------------

    predictions = current_model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, predictions)

    results.append({
        "Model": name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2 Score": r2,
        "Best Parameters": grid.best_params_
    })

    print("Best Parameters:", grid.best_params_)
    print("MAE:", mae)
    print("MSE:", mse)
    print("RMSE:", rmse)
    print("R2 Score:", r2)

    if grid.best_score_ > best_score:
        best_score = grid.best_score_
        best_model = current_model
        best_name = name

# --------------------------------
# 8. COMPARE MODELS
# --------------------------------

results_df = pd.DataFrame(results)

print("\nMODEL COMPARISON")
print(
    results_df.drop(columns=["Best Parameters"])
    .sort_values("MAE")
)

# --------------------------------
# 9. SAVE BEST MODEL
# --------------------------------

models_dir = BASE_DIR / "models"
models_dir.mkdir(parents=True, exist_ok=True)

joblib.dump(
    {
        "model": best_model,
        "model_name": best_name,
        "features": FEATURES
    },
    models_dir / "insurance_model.pkl"
)

# Save comparison
results_df.to_csv(
    models_dir / "model_comparison.csv",
    index=False
)

print("\nBest Model:", best_name)
print("Model saved successfully!")
