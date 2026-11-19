from docx import Document
from pathlib import Path

# Create document
doc = Document()

doc.add_heading(
    "Day 42 - Encoding and Scaling",
    level=0
)

doc.add_heading("1. Objective", level=1)
doc.add_paragraph(
    "The objective of preprocessing is to convert customer data "
    "into a suitable format for machine learning algorithms."
)

doc.add_heading("2. Feature and Target Separation", level=1)
doc.add_paragraph(
    "The input features are stored in X, and the target variable "
    "Churn is stored in y. CustomerID is excluded because it is "
    "only an identifier."
)

doc.add_heading("3. Numerical and Categorical Features", level=1)
doc.add_paragraph(
    "Numerical features contain measurable numeric values. "
    "Categorical features contain labels or groups."
)

doc.add_heading("4. One-Hot Encoding", level=1)
doc.add_paragraph(
    "One-Hot Encoding converts categorical values into separate "
    "binary columns containing 0 and 1."
)

doc.add_heading("5. StandardScaler", level=1)
doc.add_paragraph(
    "StandardScaler standardizes numerical features using the formula:"
)
doc.add_paragraph("z = (x - mean) / standard deviation")

doc.add_paragraph(
    "Scaling is useful for algorithms such as Logistic Regression. "
    "Tree-based models generally do not require scaling."
)

doc.add_heading("6. Train-Test Split", level=1)
doc.add_paragraph(
    "The dataset was divided into 80% training data and 20% testing "
    "data using stratify to preserve the target distribution."
)

doc.add_heading("7. Preprocessing Pipeline", level=1)
doc.add_paragraph(
    "A ColumnTransformer combines numerical and categorical "
    "transformations."
)

doc.add_paragraph(
    "Numerical pipeline: Median imputation followed by StandardScaler."
)

doc.add_paragraph(
    "Categorical pipeline: Most-frequent imputation followed by "
    "One-Hot Encoding."
)

doc.add_paragraph(
    "The pipeline is fitted on training data only. The same fitted "
    "transformations are applied to testing data to prevent data leakage."
)

doc.add_heading("8. Final Results", level=1)

results = [
    ("Training records", "6400"),
    ("Testing records", "1600"),
    ("Processed training features", "61"),
    ("Processed testing features", "61")
]

table = doc.add_table(rows=1, cols=2)
table.style = "Table Grid"

table.rows[0].cells[0].text = "Description"
table.rows[0].cells[1].text = "Result"

for description, result in results:
    cells = table.add_row().cells
    cells[0].text = description
    cells[1].text = result

doc.add_heading("9. Conclusion", level=1)
doc.add_paragraph(
    "The preprocessing process was completed successfully. "
    "The dataset is now transformed into numerical features suitable "
    "for machine learning model development."
)

# Save document
output_path = (
    Path(__file__).resolve().parent
    / "preprocessing_documentation.docx"
)

doc.save(output_path)

print("Documentation created successfully!")
print("Saved at:", output_path)