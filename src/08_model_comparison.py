import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = PROJECT_DIR / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

results = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Churn Precision",
        "Churn Recall",
        "Churn F1-score",
        "ROC-AUC"
    ],
    "Logistic Regression": [
        0.8594, 0.73, 0.35, 0.47, 0.8556
    ],
    "Random Forest": [
        0.8456, 0.59, 0.48, 0.53, 0.8281
    ]
})

print("--- MODEL COMPARISON ---")
print(results.to_string(index=False))

output_path = REPORTS_DIR / "model_comparison.csv"
results.to_csv(output_path, index=False)

print("\nComparison saved to:", output_path)