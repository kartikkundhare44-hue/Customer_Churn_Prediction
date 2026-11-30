
from pathlib import Path
import pandas as pd
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, Image, KeepTogether
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch

PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = PROJECT_DIR / "reports"
PDF_PATH = REPORT_DIR / "Customer_Churn_Prediction_Final_Report.pdf"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

styles = getSampleStyleSheet()
styles["Title"].alignment = TA_CENTER
styles["Title"].fontSize = 19
styles["Heading1"].spaceBefore = 16
styles["Normal"].leading = 15

doc = SimpleDocTemplate(
    str(PDF_PATH),
    pagesize=(595, 842),
    rightMargin=45,
    leftMargin=45,
    topMargin=45,
    bottomMargin=45
)

story = []

def add_heading(text):
    story.append(Paragraph(text, styles["Heading1"]))
    story.append(Spacer(1, 8))

def add_text(text):
    story.append(Paragraph(text, styles["Normal"]))
    story.append(Spacer(1, 10))

def add_table(data, widths=None):
    table = Table(data, colWidths=widths, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#EEF3F8")]),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(table)
    story.append(Spacer(1, 12))

# Title
story.append(Paragraph(
    "CUSTOMER CHURN PREDICTION",
    styles["Title"]
))
story.append(Paragraph(
    "Final Machine Learning Project Report",
    styles["Title"]
))
story.append(Spacer(1, 25))

# Introduction
add_heading("1. Introduction")
add_text(
    "Customer churn refers to customers discontinuing a company's "
    "services. Predicting churn helps businesses identify customers "
    "who may leave and plan suitable retention strategies."
)

# Objective
add_heading("2. Project Objectives")
add_text(
    "The objective of this project is to analyze customer data, "
    "identify patterns associated with churn, compare machine "
    "learning algorithms, and develop a model to predict churn risk."
)

# Dataset
add_heading("3. Dataset Information")
add_text(
    "The dataset contains 8,000 customer records. "
    "The target variable is Churn, with two classes: Yes and No. "
    "The project uses customer demographic, service, billing, "
    "and engagement-related information."
)

# Data cleaning
add_heading("4. Data Cleaning and Preprocessing")
add_text(
    "Data cleaning included checking duplicates, missing values, "
    "data types, and inconsistent entries. Preprocessing included "
    "median and most-frequent imputation, StandardScaler for "
    "numeric features, and OneHotEncoder for categorical features."
)
add_text(
    "An 80:20 stratified train-test split was used, with "
    "6,400 training records and 1,600 testing records. "
    "After encoding, the model used 61 processed features."
)

# Models
add_heading("5. Machine Learning Models")
add_text(
    "Three algorithms were compared: Logistic Regression, "
    "Decision Tree, and Random Forest. Hyperparameter tuning "
    "was performed to improve their F1-scores."
)

# Model comparison
add_heading("6. Model Comparison")

comparison_path = REPORT_DIR / "model_comparison.csv"
comparison = pd.read_csv(comparison_path)

comparison_data = [
    ["Model", "Baseline F1", "Tuned F1"]
]

for _, row in comparison.iterrows():
    comparison_data.append([
        str(row["Model"]),
        f'{float(row["Baseline_F1"]):.4f}',
        f'{float(row["Tuned_F1"]):.4f}'
    ])

add_table(comparison_data, [220, 130, 130])

# Final model
add_heading("7. Final Random Forest Model")
add_text(
    "Random Forest was selected because it achieved the "
    "highest tuned F1-score among the compared models."
)

metrics = [
    ["Metric", "Result"],
    ["Accuracy", "0.8250"],
    ["Precision", "0.5116"],
    ["Recall", "0.6146"],
    ["F1-score", "0.5584"],
    ["ROC-AUC", "0.8329"],
]

add_table(metrics, [240, 240])

# Feature importance
add_heading("8. Feature Importance")

feature_path = REPORT_DIR / "top_10_features.csv"
features = pd.read_csv(feature_path)

feature_data = [["Feature", "Importance"]]

for _, row in features.iterrows():
    feature_data.append([
        str(row["Feature"]),
        f'{float(row["Importance"]):.6f}'
    ])

add_table(feature_data, [330, 150])

chart_path = REPORT_DIR / "feature_importance.png"

if chart_path.exists():
    story.append(Spacer(1, 10))
    story.append(Image(
        str(chart_path),
        width=6.4 * inch,
        height=3.6 * inch,
        kind="proportional"
    ))

add_text(
    "Engagement Score and Month-to-month Contract are the "
    "two highest-ranked features in the final model. "
    "Feature importance indicates predictive contribution, "
    "not a causal relationship."
)

# Prediction
add_heading("9. Prediction Testing")
add_text(
    "The saved model was loaded successfully using joblib. "
    "For one sample customer, it predicted No Churn with "
    "an estimated churn probability of 12.97%."
)

# Limitations
add_heading("10. Limitations")
add_text(
    "Model predictions are estimates and should not be treated "
    "as guarantees. Feature importance does not establish "
    "causation. The model should be validated on new data "
    "before practical business deployment."
)

# Conclusion
add_heading("11. Conclusion")
add_text(
    "This project demonstrates an end-to-end machine learning "
    "workflow for customer churn prediction. Among the tested "
    "models, tuned Random Forest achieved the best F1-score "
    "of 0.5584. The saved model can generate churn predictions "
    "using its integrated preprocessing pipeline."
)

# Future scope
add_heading("12. Future Scope")
add_text(
    "Future improvements may include testing additional "
    "algorithms, adjusting classification thresholds, "
    "improving feature engineering, and evaluating model "
    "performance on new customer data."
)

doc.build(story)

print("Final project report created successfully!")
print("PDF saved at:", PDF_PATH)
