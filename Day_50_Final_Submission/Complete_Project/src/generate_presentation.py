
from pathlib import Path
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = PROJECT_DIR / "reports"
OUTPUT_DIR = PROJECT_DIR / "presentation"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "Customer_Churn_Prediction_Final_Presentation.pptx"

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(20, 45, 80)
BLUE = RGBColor(35, 105, 175)

def add_slide(title, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title

    title_frame = slide.shapes.title.text_frame
    for paragraph in title_frame.paragraphs:
        paragraph.font.size = Pt(30)
        paragraph.font.bold = True
        paragraph.font.color.rgb = NAVY

    frame = slide.placeholders[1].text_frame
    frame.clear()

    for index, item in enumerate(bullets):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.text = item
        paragraph.font.size = Pt(21)
        paragraph.space_after = Pt(15)

    return slide

# Slide 1: Title
slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "Customer Churn Prediction"
slide.placeholders[1].text = "Final Machine Learning Project Presentation"

# Slide 2: Introduction
add_slide("Project Introduction", [
    "Customer churn means customers stop using a company's services.",
    "Predicting churn helps identify customers who may leave.",
    "Machine learning can support customer retention decisions."
])

# Slide 3: Objectives
add_slide("Project Objectives", [
    "Analyze customer data and churn patterns.",
    "Clean and preprocess customer information.",
    "Train and compare machine learning models.",
    "Predict churn risk and interpret important features."
])

# Slide 4: Dataset
add_slide("Dataset Overview", [
    "Total customer records: 8,000",
    "Target column: Churn (Yes / No)",
    "Training records: 6,400",
    "Testing records: 1,600",
    "Processed features after encoding: 61"
])

# Slide 5: Preprocessing
add_slide("Data Cleaning and Preprocessing", [
    "Checked missing values, duplicates, and data types.",
    "Used median imputation for numeric features.",
    "Used most-frequent imputation for categorical features.",
    "Applied StandardScaler and OneHotEncoder.",
    "Used an 80:20 stratified train-test split."
])

# Slide 6: Models
add_slide("Machine Learning Models", [
    "Logistic Regression",
    "Decision Tree",
    "Random Forest",
    "Compared model performance using F1-score.",
    "Selected tuned Random Forest as the final model."
])

# Slide 7: Model Comparison
comparison = pd.read_csv(REPORT_DIR / "model_comparison.csv")

bullets = [
    f'{row["Model"]}: Tuned F1 = {float(row["Tuned_F1"]):.4f}'
    for _, row in comparison.iterrows()
]
bullets.append("Random Forest achieved the highest tuned F1-score.")

add_slide("Model Comparison", bullets)

# Slide 8: Final Model Results
add_slide("Final Random Forest Performance", [
    "Accuracy: 82.50%",
    "Precision: 51.16%",
    "Recall: 61.46%",
    "F1-score: 0.5584",
    "ROC-AUC: 0.8329"
])

# Slide 9: Feature Importance
slide = add_slide("Feature Importance", [
    "Engagement Score is the highest-ranked feature.",
    "Month-to-month Contract is the second highest.",
    "Satisfaction Score and Total Charges are also important."
])

chart_path = REPORT_DIR / "feature_importance.png"

if chart_path.exists():
    slide.shapes.add_picture(
        str(chart_path),
        Inches(6.8),
        Inches(2.4),
        width=Inches(5.8)
    )

# Slide 10: Conclusion
add_slide("Conclusion and Future Scope", [
    "Completed an end-to-end churn prediction workflow.",
    "Tuned Random Forest achieved the best F1-score of 0.5584.",
    "Saved the trained model with preprocessing using joblib.",
    "Future work: threshold tuning and testing on new data.",
    "Feature importance does not prove causation."
])

prs.save(OUTPUT_FILE)

print("PowerPoint presentation created successfully!")
print("Saved at:", OUTPUT_FILE)
print("Total slides:", len(prs.slides))
