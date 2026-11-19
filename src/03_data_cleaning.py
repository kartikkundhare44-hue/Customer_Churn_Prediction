import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_DIR
    / "data"
    / "raw"
    / "Customer_Churn_Prediction_8000_Records.csv"
)

OUTPUT_PATH = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "customer_churn_cleaned.csv"
)

# Load dataset
df = pd.read_csv(DATA_PATH)

print("--- BEFORE CLEANING ---")
print("Missing values:", df.isnull().sum().sum())

# Fill missing categorical values with mode
df["OnlineBackup"] = df["OnlineBackup"].fillna(
    df["OnlineBackup"].mode()[0]
)

# Fill missing numerical values with median
numerical_columns = [
    "AvgMonthlyDataUsageGB",
    "SatisfactionScore",
    "DaysSinceLastContact"
]

for column in numerical_columns:
    df[column] = df[column].fillna(df[column].median())

# Create processed folder if it doesn't exist
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# Save cleaned dataset
df.to_csv(OUTPUT_PATH, index=False)

print("\n--- AFTER CLEANING ---")
print("Missing values:", df.isnull().sum().sum())
print("Dataset shape:", df.shape)
print("Cleaned dataset saved to:", OUTPUT_PATH)