from docx import Document
from pathlib import Path
import pandas as pd

# Create Word document
doc = Document()

doc.add_heading("Day 43 — Train-Test Split", 0)
doc.add_paragraph("Project: Customer Churn Prediction")

doc.add_heading("1. Objective", level=1)
doc.add_paragraph(
    "To divide customer data into training and testing sets "
    "so the model can be evaluated on unseen customers."
)

doc.add_heading("2. Train-Test Split", level=1)
doc.add_paragraph(
    "The dataset is divided into 80% training data and "
    "20% testing data using random_state=42 and stratify=y."
)

doc.add_heading("3. Class Distribution", level=1)

folder = Path(__file__).resolve().parent
summary = pd.read_csv(folder / "split_summary.csv")

table = doc.add_table(rows=1, cols=len(summary.columns))
table.style = "Table Grid"

for i, column in enumerate(summary.columns):
    table.rows[0].cells[i].text = column

for _, record in summary.iterrows():
    cells = table.add_row().cells
    for i, value in enumerate(record):
        cells[i].text = str(value)

doc.add_heading("4. Data Leakage Prevention", level=1)
doc.add_paragraph(
    "Preprocessing must be fitted only on training data. "
    "The test set must not be used for fitting scalers, "
    "encoders, feature selection, or hyperparameter tuning."
)

doc.add_heading("5. Machine Learning Pipelines", level=1)
doc.add_paragraph(
    "Scikit-learn pipelines were prepared for Logistic "
    "Regression, Decision Tree, and Random Forest. "
    "Each pipeline combines preprocessing with a model."
)

doc.add_heading("6. Conclusion", level=1)
doc.add_paragraph(
    "The dataset was split using stratification to preserve "
    "the churn class distribution. The test set is reserved "
    "for final model evaluation."
)

output = folder / "Data_Splitting_Notes.docx"
doc.save(output)

print("Word document created successfully!")
print("Saved at:", output)