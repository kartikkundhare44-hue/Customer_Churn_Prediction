from docx import Document
from pathlib import Path
import pandas as pd

# Locate Day 45 folder
folder = Path(__file__).resolve().parent

# Load actual model comparison results
comparison = pd.read_csv(
    folder / "model_comparison_day45.csv"
)

# Create Word document
doc = Document()

doc.add_heading("Day 45 — Decision Tree Analysis", 0)
doc.add_paragraph("Project: Customer Churn Prediction")

doc.add_heading("1. Objective", level=1)
doc.add_paragraph(
    "To train a Decision Tree classifier and compare "
    "its performance with Logistic Regression."
)

doc.add_heading("2. Decision Tree Algorithm", level=1)
doc.add_paragraph(
    "A Decision Tree is a supervised machine learning "
    "algorithm that makes predictions using decision rules. "
    "It contains root nodes, decision nodes, and leaf nodes."
)

doc.add_heading("3. Model Training", level=1)
doc.add_paragraph(
    "The dataset contains 8,000 customer records. "
    "An 80:20 stratified train-test split was used. "
    "The model was trained using 6,400 records and "
    "evaluated using 1,600 records."
)

doc.add_heading("4. Model Comparison", level=1)

# Create comparison table
table = doc.add_table(
    rows=1,
    cols=len(comparison.columns)
)
table.style = "Table Grid"

for i, column in enumerate(comparison.columns):
    table.rows[0].cells[i].text = column

for _, record in comparison.iterrows():
    cells = table.add_row().cells
    for i, value in enumerate(record):
        cells[i].text = (
            f"{value:.4f}"
            if isinstance(value, (float, int))
            else str(value)
        )

doc.add_heading("5. Tree Complexity and Overfitting", level=1)
doc.add_paragraph(
    "A very deep Decision Tree can overfit by learning "
    "training data too closely. A shallow tree may "
    "underfit by missing useful patterns."
)
doc.add_paragraph(
    "Training and testing performance should be compared "
    "to identify possible overfitting. Cross-validation "
    "on training data can provide additional evidence."
)

doc.add_heading("6. Conclusion", level=1)
doc.add_paragraph(
    "The Decision Tree model was compared with Logistic "
    "Regression using Accuracy, Precision, Recall, "
    "F1-score, and ROC-AUC. The comparison provides "
    "a basis for further model evaluation and tuning."
)

# Save Word document
output = folder / "Decision_Tree_Analysis.docx"
doc.save(output)

print("Decision Tree Analysis created successfully!")
print("Saved at:", output)
