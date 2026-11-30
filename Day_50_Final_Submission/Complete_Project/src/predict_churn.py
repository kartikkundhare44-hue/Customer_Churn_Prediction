
from pathlib import Path
import pandas as pd
import joblib

PROJECT_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_DIR / "models" / "final_model.joblib"
DATA_PATH = PROJECT_DIR / "data" / "processed" / "feature_engineered_data.csv"

# Load the saved model
model = joblib.load(MODEL_PATH)

# Load sample customer data
df = pd.read_csv(DATA_PATH)

# Select one customer for testing
customer = df.drop(columns=["Churn", "CustomerID"]).iloc[[0]]

# Predict customer churn
prediction = model.predict(customer)[0]
probability = model.predict_proba(customer)[0][1]

print("Model loaded successfully!")
print("Customer churn prediction:", "Yes" if prediction == 1 else "No")
print(f"Churn probability: {probability:.2%}")
