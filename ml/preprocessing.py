
import pandas as pd

REQUIRED_COLUMNS = [
    "customer_name",
    "age",
    "weight_kg",
    "bmi",
    "insurance_cover_lakh",
    "policy_term_years",
    "premium_inr"
]

NUMERIC_COLUMNS = [
    "age", "weight_kg", "bmi",
    "insurance_cover_lakh",
    "policy_term_years",
    "premium_inr"
]

FEATURES = [
    "age",
    "weight_kg",
    "bmi",
    "insurance_cover_lakh",
    "policy_term_years",
    "age_squared",
    "coverage_per_year"
]

def clean_dataset(df):

    df = df.copy()
    df.columns = df.columns.str.strip()

    if not set(REQUIRED_COLUMNS).issubset(df.columns):
        raise ValueError("Dataset columns do not match requirements")

    df = df[REQUIRED_COLUMNS].copy()
    df = df.drop_duplicates()

    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["premium_inr"])
    df = df[df["premium_inr"] > 0].copy()

    valid = (
        df["age"].isna() | df["age"].between(18, 100)
    )
    valid &= (
        df["weight_kg"].isna() |
        df["weight_kg"].between(20, 300)
    )
    valid &= (
        df["bmi"].isna() |
        df["bmi"].between(10, 80)
    )
    valid &= (
        df["insurance_cover_lakh"].isna() |
        (df["insurance_cover_lakh"] > 0)
    )
    valid &= (
        df["policy_term_years"].isna() |
        (df["policy_term_years"] > 0)
    )

    return df[valid].copy()


def create_features(data):

    data = data.copy()

    data["age_squared"] = data["age"] ** 2

    data["coverage_per_year"] = (
        data["insurance_cover_lakh"] /
        data["policy_term_years"].replace(0, float("nan"))
    )

    return data[FEATURES]
