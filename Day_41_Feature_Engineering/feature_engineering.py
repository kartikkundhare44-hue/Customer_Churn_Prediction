from pathlib import Path
import pandas as pd

# Find the project folder
current_dir = Path(__file__).resolve().parent
project_dir = current_dir.parent

# Load cleaned dataset
input_path = (
    project_dir
    / "Day_38_Data_Cleaning"
    / "cleaned_customer_churn.csv"
)

df = pd.read_csv(input_path)

# Create tenure groups
df["Tenure_Group"] = pd.cut(
    df["TenureMonths"],
    bins=[-1, 12, 36, float("inf")],
    labels=["New", "Medium", "Long-term"]
)

# Create spending categories
df["Spending_Category"] = pd.cut(
    df["MonthlyCharges"],
    bins=[-float("inf"), 40, 80, float("inf")],
    labels=["Low Spending", "Medium Spending", "High Spending"]
)

# Convert complaints into numbers
complaint_numeric = df["ComplaintRaised"].map({
    "Yes": 1,
    "No": 0
})

# Create engagement score
df["Engagement_Score"] = (
    df["SatisfactionScore"]
    - df["SupportCallsLast90Days"]
    - complaint_numeric
)

# Save feature-engineered dataset
output_path = current_dir / "feature_engineered_data.csv"
df.to_csv(output_path, index=False)

print("Feature engineering completed successfully!")
print("Dataset shape:", df.shape)
print("Saved at:", output_path)