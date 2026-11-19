import pandas as pd
from pathlib import Path

# Set project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_DIR
    / "data"
    / "raw"
    / "Customer_Churn_Prediction_8000_Records.csv"
)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- TOTAL MISSING VALUES ---")
print(df.isnull().sum().sum())

# Check duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

# Check duplicate customer IDs
print("\n--- DUPLICATE CUSTOMER IDs ---")
print(df["CustomerID"].duplicated().sum())

# Check target distribution
print("\n--- CHURN DISTRIBUTION ---")
print(df["Churn"].value_counts())

print("\n--- CHURN PERCENTAGE ---")
print(df["Churn"].value_counts(normalize=True).mul(100).round(2))