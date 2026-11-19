from pathlib import Path
import pandas as pd
from docx import Document
from docx.shared import Inches, Pt

# Set paths
project_root = Path(__file__).resolve().parent.parent
output_dir = project_root / "Day_47_Model_Evaluation"

# Load model evaluation results
df = pd.read_csv(output_dir / "model_evaluation.csv")

# Create Word document
doc = Document()

doc.add_heading("Customer Churn Prediction", 0)
doc.add_heading("Day 47 - Model Evaluation Report", level=1)

doc.add_paragraph(
    "Objective: Evaluate Logistic Regression, Decision Tree, "
    "and Random Forest using classification metrics and "
    "understand their business impact."
)

# Evaluation metrics
doc.add_heading("1. Model Performance Comparison", level=1)

table = doc.add_table(rows=1, cols=len(df.columns))
table.style = "Table Grid"

for i, column in enumerate(df.columns):
    table.rows[0].cells[i].text = column

for _, row in df.iterrows():
    cells = table.add_row().cells
    for i, value in enumerate(row):
        cells[i].text = (
            f"{value:.4f}"
            if isinstance(value, (int, float))
            else str(value)
        )

# Metric explanations
doc.add_heading("2. Evaluation Metrics", level=1)

metrics = {
    "Accuracy": "Percentage of all predictions that are correct.",
    "Precision": "Percentage of predicted churners who actually churn.",
    "Recall": "Percentage of actual churners correctly identified.",
    "F1-Score": "Harmonic mean of precision and recall.",
    "ROC-AUC": "Measures how well a model distinguishes churners from non-churners across classification thresholds."
}

for metric, explanation in metrics.items():
    doc.add_paragraph(f"{metric}: {explanation}", style="List Bullet")

# Why accuracy is insufficient
doc.add_heading("3. Why Accuracy Alone Is Not Enough", level=1)

doc.add_paragraph(
    "Customer churn datasets may contain more retained customers "
    "than churned customers. A model can achieve high accuracy by "
    "predicting most customers as retained while missing actual churners. "
    "Therefore, recall, precision, F1-score, and ROC-AUC must also be considered."
)

# Confusion matrices
doc.add_heading("4. Confusion Matrix Analysis", level=1)

doc.add_paragraph(
    "True Negative (TN): A retained customer correctly predicted as retained.\n"
    "False Positive (FP): A retained customer incorrectly predicted as churn.\n"
    "False Negative (FN): A churned customer incorrectly predicted as retained.\n"
    "True Positive (TP): A churned customer correctly predicted as churn."
)

matrix_dir = output_dir / "confusion_matrices"

for name, filename in [
    ("Logistic Regression", "logistic_regression_confusion_matrix.png"),
    ("Random Forest", "random_forest_confusion_matrix.png"),
    ("Decision Tree", "decision_tree_confusion_matrix.png")
]:
    image_path = matrix_dir / filename

    if image_path.exists():
        doc.add_heading(name, level=2)
        doc.add_picture(str(image_path), width=Inches(5.5))
    else:
        print(f"Warning: Missing image {filename}")

# Business impact
doc.add_heading("5. Business Cost of Errors", level=1)

doc.add_paragraph(
    "False negatives represent customers who actually churn but are "
    "not identified by the model. The company may lose opportunities "
    "to offer retention support."
)

doc.add_paragraph(
    "False positives represent retained customers incorrectly flagged "
    "as likely to churn. Unnecessary retention offers may increase costs."
)

doc.add_paragraph(
    "The company should consider customer value, retention campaign "
    "costs, and the consequences of missed churn predictions."
)

# Model comparison
doc.add_heading("6. Key Findings", level=1)

doc.add_paragraph(
    "Logistic Regression achieved the highest accuracy (85.94%) "
    "and ROC-AUC (85.56%)."
)

doc.add_paragraph(
    "Random Forest achieved the highest recall (48.26%) "
    "and F1-score (52.95%)."
)

doc.add_paragraph(
    "Decision Tree achieved an accuracy of 79.81%, "
    "with lower overall performance than the other models."
)

# Conclusion
doc.add_heading("7. Conclusion", level=1)

doc.add_paragraph(
    "Random Forest is a promising model for customer churn detection "
    "because it identified a larger proportion of actual churners. "
    "However, Logistic Regression showed stronger overall discrimination "
    "based on ROC-AUC. The final model should be selected according "
    "to business costs, customer retention priorities, and appropriate "
    "decision thresholds."
)

# Save report
report_path = output_dir / "Model_Evaluation_Report.docx"
doc.save(report_path)

print("Model Evaluation Report created successfully!")
print("Saved to:", report_path)