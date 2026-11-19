
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = (
    PROJECT_DIR / "data" / "raw"
    / "Customer_Churn_Prediction_8000_Records.csv"
)

OUTPUT_DIR = PROJECT_DIR / "Day_38_Data_Cleaning"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CLEAN_PATH = OUTPUT_DIR / "cleaned_customer_churn.csv"
LOG_PATH = OUTPUT_DIR / "Data_Cleaning_Log.xlsx"

# Load original dataset
df = pd.read_csv(RAW_PATH)
original_rows = len(df)
original_columns = len(df.columns)
original_missing = int(df.isna().sum().sum())

# Record missing values before cleaning
missing_report = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isna().sum().values,
    "Missing %": (
        df.isna().sum().values / len(df) * 100
    ).round(2)
})

# Record initial data types
initial_dtypes = df.dtypes.astype(str).to_dict()

# Check duplicates before making changes
duplicate_rows = int(df.duplicated().sum())
duplicate_ids = int(df["CustomerID"].duplicated().sum())

# Remove exact duplicate rows only
df = df.drop_duplicates().copy()

# Convert known numeric columns
numeric_columns = [
    "SeniorCitizen", "TenureMonths", "MonthlyCharges",
    "TotalCharges", "SupportCallsLast90Days",
    "AvgMonthlyDataUsageGB", "AvgMonthlyCalls",
    "SatisfactionScore", "DaysSinceLastContact"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

# Keep customer IDs as identifiers
df["CustomerID"] = df["CustomerID"].astype("string").str.strip()

# Standardize whitespace and capitalization in text columns
text_columns = df.select_dtypes(
    include=["object", "str", "string"]
).columns.tolist()

for column in text_columns:
    df[column] = df[column].map(
        lambda value: value.strip()
        if isinstance(value, str) else value
    )

    # Map capitalization variants to the most common spelling
    non_null = df[column].dropna()
    if not non_null.empty:
        canonical = {}
        for value in non_null:
            canonical.setdefault(value.casefold(), value)

        df[column] = df[column].map(
            lambda value: canonical.get(value.casefold(), value)
            if isinstance(value, str) else value
        )

# Record invalid target labels; do not invent labels
valid_churn = ["No", "Yes"]
invalid_target_count = int(
    (~df["Churn"].isin(valid_churn) & df["Churn"].notna()).sum()
)

# Unknown target values cannot be used for supervised training.
# Exclude rows with missing or invalid target labels.
unknown_target = df["Churn"].isna() | ~df["Churn"].isin(valid_churn)
unknown_target_count = int(unknown_target.sum())
df = df.loc[~unknown_target].copy()

# Impute missing feature values only
categorical_missing_filled = {}
numerical_missing_filled = {}

for column in df.columns:
    if column in ["CustomerID", "Churn"]:
        continue

    missing_count = int(df[column].isna().sum())
    if missing_count == 0:
        continue

    if pd.api.types.is_numeric_dtype(df[column]):
        median_value = df[column].median()
        if pd.notna(median_value):
            df[column] = df[column].fillna(median_value)
            numerical_missing_filled[column] = missing_count
    else:
        mode_values = df[column].mode(dropna=True)
        if not mode_values.empty:
            df[column] = df[column].fillna(mode_values.iloc[0])
            categorical_missing_filled[column] = missing_count

# Investigate possible numeric outliers using IQR.
# Do not delete unusual values automatically.
outlier_rows = []

for column in df.select_dtypes(include="number").columns:
    values = df[column].dropna()

    if values.empty:
        continue

    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outlier_rows.append({
        "Column": column,
        "Minimum": values.min(),
        "Maximum": values.max(),
        "IQR Lower Bound": lower,
        "IQR Upper Bound": upper,
        "Potential Outliers": int(
            ((values < lower) | (values > upper)).sum()
        )
    })

outlier_report = pd.DataFrame(outlier_rows)

# Save cleaned data
df.to_csv(CLEAN_PATH, index=False)

# Build a reproducible cleaning log
log_rows = [
    ("Original row count", original_rows),
    ("Original column count", original_columns),
    ("Missing values identified", original_missing),
    ("Exact duplicate rows identified", duplicate_rows),
    ("Duplicate customer IDs identified", duplicate_ids),
    ("Invalid non-null churn labels identified", invalid_target_count),
    ("Rows excluded for unknown/invalid target", unknown_target_count),
    ("Numeric columns checked for conversion", len(numeric_columns)),
    ("Numerical columns with missing values imputed",
     len(numerical_missing_filled)),
    ("Categorical columns with missing values imputed",
     len(categorical_missing_filled)),
    ("Final row count", len(df)),
    ("Final missing values", int(df.isna().sum().sum()))
]

cleaning_log = pd.DataFrame(
    log_rows, columns=["Cleaning Activity", "Result"]
)

dtype_report = pd.DataFrame({
    "Column": df.columns,
    "Original Data Type": [
        initial_dtypes.get(column, "Not available")
        for column in df.columns
    ],
    "Final Data Type": df.dtypes.astype(str).values
})

with pd.ExcelWriter(LOG_PATH, engine="openpyxl") as writer:
    cleaning_log.to_excel(
        writer, sheet_name="Cleaning Log", index=False
    )
    missing_report.to_excel(
        writer, sheet_name="Missing Values Before", index=False
    )
    dtype_report.to_excel(
        writer, sheet_name="Data Types", index=False
    )
    outlier_report.to_excel(
        writer, sheet_name="Outlier Investigation", index=False
    )

print("--- DAY 38 DATA CLEANING COMPLETE ---")
print("Original rows:", original_rows)
print("Exact duplicate rows identified:", duplicate_rows)
print("Duplicate customer IDs identified:", duplicate_ids)
print("Original missing values:", original_missing)
print("Rows excluded for unknown/invalid target:", unknown_target_count)
print("Final rows:", len(df))
print("Final columns:", len(df.columns))
print("Missing values remaining:", df.isna().sum().sum())
print("\nCleaned dataset:", CLEAN_PATH)
print("Cleaning log:", LOG_PATH)
print("\nMissing values filled in numeric columns:")
print(numerical_missing_filled)
print("\nMissing values filled in categorical columns:")
print(categorical_missing_filled)
print("\nOutlier investigation:")
print(outlier_report.to_string(index=False))
