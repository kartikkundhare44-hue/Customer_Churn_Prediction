from docx import Document
from pathlib import Path
import pandas as pd

# Locate the Day 44 folder
folder = Path(__file__).resolve().parent

# Load actual model results
metrics = pd.read_csv(folder / "baseline_metrics.csv")
m = metrics.iloc[0]

# Create Word document
doc = Document()

doc.add_heading("Day 44 — Logistic Regression", 0)
doc.add_paragraph("Project: Customer Churn Prediction")

doc.add_heading("1. Objective", level=1)
doc.add_paragraph(
    "To build and evaluate a Logistic Regression baseline "
    "model for predicting customer churn."
)

doc.add_heading("2. Model Description", level=1)
doc.add_paragraph(
    "Logistic Regression is a supervised classification "
    "algorithm that estimates the probability of customer churn. "
    "A default threshold of 0.5 is used for class prediction."
)

doc.add_heading("3. Dataset and Training", level=1)
doc.add_paragraph(
    "The dataset contains 8,000 customers. An 80:20 "
    "stratified split was used, with 6,400 training records "
    "and 1,600 testing records. Preprocessing and model "
    "training were performed using training data only."
)

doc.add_heading("4. Evaluation Metrics", level=1)

table = doc.add_table(rows=1, cols=2)
table.style = "Table Grid"
table.rows[0].cells[0].text = "Metric"
table.rows[0].cells[1].text = "Value"

for name in ["Accuracy", "Precision", "Recall", "F1_Score", "ROC_AUC"]:
    cells = table.add_row().cells
    cells[0].text = name.replace("_", " ")
    cells[1].text = f"{m[name]:.4f}"

doc.add_heading("5. Confusion Matrix Analysis", level=1)

tn = int(m["True_Negatives"])
fp = int(m["False_Positives"])
fn = int(m["False_Negatives"])
tp = int(m["True_Positives"])

doc.add_paragraph(f"Correctly classified customers: {tn + tp}")
doc.add_paragraph(f"Churners missed by the model: {fn}")
doc.add_paragraph(f"Incorrectly predicted churners: {fp}")
doc.add_paragraph(f"Correctly identified churners: {tp}")

doc.add_heading("6. Model Limitations", level=1)
doc.add_paragraph(
    "Logistic Regression may not capture complex nonlinear "
    "relationships. The default classification threshold "
    "may also miss some customers who churn. Model performance "
    "should be compared with other algorithms."
)

doc.add_heading("7. Conclusion", level=1)
doc.add_paragraph(
    "Logistic Regression provides a baseline for customer churn "
    "prediction. Its measured performance will be compared "
    "with Decision Tree and Random Forest models."
)

# Save document
output = folder / "Baseline_Model_Analysis.docx"
doc.save(output)

print("Baseline Model Analysis created successfully!")
print("Saved at:", output)