import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns


file_path = Path(__file__).resolve().parent.parent / "dataset" / "insurance.csv"

if not file_path.exists():
    raise FileNotFoundError(f"Dataset not found at: {file_path}")

df = pd.read_csv(file_path)

# Number of rows and columns
print(df.shape)

# Column names
print(df.columns)

# Data types
print(df.dtypes)

# Dataset information
df.info()

# Statistical summary
print(df.describe())

# Check first 10 records
print(df.head(10))

# Check missing values
print(df.isnull().sum())

# Count duplicates
print("Duplicate records:", df.duplicated().sum())

# Standardize column names
df.columns = df.columns.str.strip()

# Remove duplicate rows
df = df.drop_duplicates().copy()

# Required columns
required_columns = [
    "customer_name",
    "age",
    "weight_kg",
    "bmi",
    "insurance_cover_lakh",
    "policy_term_years",
    "premium_inr"
]

# Check required columns
missing_columns = set(required_columns) - set(df.columns)

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

# Convert numeric columns
numeric_columns = [
    "age",
    "weight_kg",
    "bmi",
    "insurance_cover_lakh",
    "policy_term_years",
    "premium_inr"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove rows with missing target
df = df.dropna(subset=["premium_inr"])

# Remove impossible or invalid values
df = df[
    (df["age"].isna() | df["age"].between(18, 100)) &
    (df["weight_kg"].isna() | df["weight_kg"].between(20, 300)) &
    (df["bmi"].isna() | df["bmi"].between(10, 80)) &
    (df["insurance_cover_lakh"].isna() |
     (df["insurance_cover_lakh"] > 0)) &
    (df["policy_term_years"].isna() |
     (df["policy_term_years"] > 0)) &
    (df["premium_inr"] > 0)
].copy()

print("After cleaning:", df.shape)
print(df.isnull().sum())

# EDA
plt.figure(figsize=(10, 6))

sns.heatmap(
    df[numeric_columns].corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Insurance Dataset Correlation")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="age",
    y="premium_inr"
)

plt.title("Age vs Insurance Premium")
plt.xlabel("Age")
plt.ylabel("Premium (INR)")

plt.show()

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="bmi",
    y="premium_inr"
)

plt.title("BMI vs Insurance Premium")
plt.show()

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="insurance_cover_lakh",
    y="premium_inr"
)

plt.title("Insurance Coverage vs Premium")
plt.show()

plt.figure(figsize=(8, 5))

sns.histplot(
    df["premium_inr"],
    kde=True
)

plt.title("Premium Distribution")
plt.show()

features = [
    "age",
    "weight_kg",
    "bmi",
    "insurance_cover_lakh",
    "policy_term_years"
]
df["age_group"] = pd.cut(
    df["age"],
    bins=[0, 25, 35, 45, 55, 100],
    labels=["Young", "Adult", "Middle", "Senior", "Older"]
)

X = df[
    [
        "age",
        "weight_kg",
        "bmi",
        "insurance_cover_lakh",
        "policy_term_years"
    ]
]

y = df["premium_inr"]

outlier_columns = [
    "age",
    "weight_kg",
    "bmi",
    "insurance_cover_lakh",
    "policy_term_years",
    "premium_inr"
]

for col in outlier_columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower) |
        (df[col] > upper)
    ]

    print(f"\n{col}")
    print("Lower limit:", lower)
    print("Upper limit:", upper)
    print("Outliers:", len(outliers))