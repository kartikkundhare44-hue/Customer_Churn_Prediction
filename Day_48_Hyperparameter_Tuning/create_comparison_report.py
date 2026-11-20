# Day 48 - Before vs After Hyperparameter Tuning Report

from pathlib import Path
import pandas as pd
from docx import Document
from docx.shared import Inches, Pt

# Locate project folder
project_root = Path(__file__).resolve().parent.parent
output_dir = project_root / "Day_48_Hyperparameter_Tuning"

# Load results
comparison = pd.read_csv(
    output_dir / "before_after_comparison.csv"
)

tuning = pd.read_csv(
    output_dir / "tuning_results.csv"
)

# Create Word document
doc = Document()

doc.add_heading(
    "Day 48 - Hyperparameter Tuning Report", 0
)

doc.add_paragraph(
    "Project: Customer Churn Prediction"
)

doc.add_paragraph(
    "Objective: Improve model performance using "
    "hyperparameter tuning and cross-validation."
)

# Section 1
doc.add_heading("1. Introduction", level=1)

doc.add_paragraph(
    "Hyperparameter tuning is the process of finding "
    "the best settings for a machine learning model. "
    "In this project, Logistic Regression, Decision Tree, "
    "and Random Forest were tuned to improve customer "
    "churn prediction performance."
)

# Section 2
doc.add_heading("2. Methodology", level=1)

doc.add_paragraph(
    "The dataset contains 8,000 customer records. "
    "It was divided into 80% training data and 20% "
    "testing data using stratified sampling. "
    "Five-fold StratifiedKFold cross-validation was used."
)

doc.add_paragraph(
    "GridSearchCV was used for Logistic Regression and "
    "Decision Tree. RandomizedSearchCV was used for "
    "Random Forest. The F1-score was selected as the "
    "optimization metric because the churn classes "
    "are imbalanced."
)

# Section 3
doc.add_heading("3. Best Hyperparameters", level=1)

for _, row in tuning.iterrows():
    doc.add_heading(row["Model"], level=2)

    doc.add_paragraph(
        f"Best Cross-Validation F1-Score: "
        f"{row['Best CV F1-Score']:.4f}"
    )

    doc.add_paragraph(
        f"Best Parameters: {row['Best Parameters']}"
    )

# Section 4
doc.add_heading(
    "4. Before vs After Performance Comparison",
    level=1
)

columns = [
    "Model",
    "Before Accuracy",
    "After Accuracy",
    "Before Precision",
    "After Precision",
    "Before Recall",
    "After Recall",
    "Before F1-Score",
    "After F1-Score",
    "Before ROC-AUC",
    "After ROC-AUC"
]

table = doc.add_table(
    rows=1,
    cols=len(columns)
)
table.style = "Table Grid"

for i, col in enumerate(columns):
    table.rows[0].cells[i].text = col

for _, row in comparison.iterrows():
    cells = table.add_row().cells

    for i, col in enumerate(columns):
        value = row[col]

        if col == "Model":
            cells[i].text = str(value)
        else:
            cells[i].text = f"{value:.4f}"

# Section 5
doc.add_heading(
    "5. F1-Score Improvement",
    level=1
)

for _, row in comparison.iterrows():
    improvement = (
        row["After F1-Score"]
        - row["Before F1-Score"]
    )

    doc.add_paragraph(
        f"{row['Model']}: "
        f"Before = {row['Before F1-Score']:.4f}, "
        f"After = {row['After F1-Score']:.4f}, "
        f"Improvement = {improvement:+.4f}"
    )

# Section 6
doc.add_heading("6. Key Findings", level=1)

best_model = comparison.loc[
    comparison["After F1-Score"].idxmax()
]

largest_improvement = comparison.assign(
    improvement=(
        comparison["After F1-Score"]
        - comparison["Before F1-Score"]
    )
).sort_values(
    "improvement",
    ascending=False
).iloc[0]

doc.add_paragraph(
    f"{best_model['Model']} achieved the highest "
    f"tuned test F1-score of "
    f"{best_model['After F1-Score']:.4f}."
)

doc.add_paragraph(
    f"{largest_improvement['Model']} showed the "
    "largest improvement in F1-score."
)

doc.add_paragraph(
    "Tuning improved the F1-score of all three models. "
    "However, some models experienced a reduction "
    "in accuracy or precision while improving recall."
)

# Section 7
doc.add_heading("7. Conclusion", level=1)

doc.add_paragraph(
    "Hyperparameter tuning improved the overall "
    "F1-score of all three customer churn prediction "
    "models. Random Forest achieved the highest "
    "tuned test F1-score among the evaluated models. "
    "The results demonstrate that tuning can improve "
    "model performance, although trade-offs between "
    "precision, recall, and accuracy must be considered."
)

# Save report
report_path = (
    output_dir / "Before_After_Comparison.docx"
)

doc.save(report_path)

print("Day 48 Word Report created successfully!")
print("Saved to:", report_path)