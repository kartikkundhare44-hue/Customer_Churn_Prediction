import pandas as pd
from pathlib import Path

# Find the project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load the original dataset
DATA_PATH = (
    PROJECT_DIR
    / "data"
    / "raw"
    / "Customer_Churn_Prediction_8000_Records.csv"
)

df = pd.read_csv(DATA_PATH)

# Display the first five records
print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

# Display dataset size
print("\n--- DATASET SIZE ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Display column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# Display dataset information
print("\n--- DATASET INFORMATION ---")
df.info()