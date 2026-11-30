
# Customer Churn Prediction Using Machine Learning

## Project Overview

This project predicts whether a customer is likely to stop using a company's services (customer churn).

The project uses machine learning to analyze customer information, identify important factors associated with churn, and estimate churn risk.

## Project Objectives

- Analyze customer behavior and churn patterns.
- Clean and preprocess customer data.
- Perform feature engineering.
- Train and compare machine learning models.
- Improve model performance using hyperparameter tuning.
- Identify important features affecting predictions.
- Save and test the final model.

## Dataset Information

- **Total Records:** 8,000
- **Target Variable:** Churn (Yes / No)
- **Training Records:** 6,400
- **Testing Records:** 1,600
- **Processed Features:** 61

The dataset includes customer service, billing, usage, satisfaction, and engagement information.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib
- Jupyter Notebook
- VS Code
- Git and GitHub

## Machine Learning Models

Three algorithms were implemented and compared:

1. Logistic Regression
2. Decision Tree
3. Random Forest

## Model Comparison

| Model | Baseline F1-score | Tuned F1-score |
|---|---:|---:|
| Logistic Regression | 0.4731 | 0.5420 |
| Decision Tree | 0.4180 | 0.4348 |
| Random Forest | 0.5295 | **0.5584** |

Random Forest achieved the highest tuned F1-score and was selected as the final model.

## Final Random Forest Performance

| Metric | Score |
|---|---:|
| Accuracy | 82.50% |
| Precision | 51.16% |
| Recall | 61.46% |
| F1-score | 0.5584 |
| ROC-AUC | 0.8329 |

## Important Features

The most important features identified by the final Random Forest model include:

1. Engagement Score
2. Month-to-month Contract
3. Satisfaction Score
4. Total Charges
5. Tenure Months
6. Two-year Contract
7. Monthly Charges
8. Average Monthly Data Usage
9. Average Monthly Calls
10. Days Since Last Contact

Feature importance measures contribution to predictions and does not establish causation.

## Project Structure

```text
Complete_Project/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
│   ├── clean_data.py
│   ├── preprocessing.py
│   ├── train_model.py
│   ├── predict_churn.py
│   ├── generate_report.py
│   └── generate_presentation.py
├── models/
│   └── final_model.joblib
├── reports/
│   ├── Customer_Churn_Prediction_Final_Report.pdf
│   ├── model_comparison.csv
│   ├── top_10_features.csv
│   └── feature_importance.png
├── presentation/
│   └── Customer_Churn_Prediction_Final_Presentation.pptx
├── README.md
└── requirements.txt
```

## How to Run the Project

### 1. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Train the Model

```bash
python src/train_model.py
```

### 3. Predict Customer Churn

```bash
python src/predict_churn.py
```

The prediction script loads the saved model and tests it on one sample customer from the feature-engineered dataset.

## Model Saving

The final trained Random Forest model is saved as:

`models/final_model.joblib`

The saved pipeline includes preprocessing and the trained classifier.

## Limitations

- Model predictions are estimates, not guarantees.
- Feature importance does not prove causation.
- The current prediction script demonstrates predictions using prepared feature-engineered data.
- The model should be evaluated on independent new data before business deployment.

## Future Scope

- Improve feature engineering.
- Compare additional machine learning algorithms.
- Optimize the classification threshold.
- Build a Streamlit prediction interface.
- Test model performance on new customer datasets.

## Conclusion

This project demonstrates an end-to-end machine learning workflow for customer churn prediction.

The tuned Random Forest model achieved the highest F1-score of **0.5584**, making it the selected model for this project.

## GitHub Repository

https://github.com/kartikkundhare44-hue/Customer_Churn_Prediction
