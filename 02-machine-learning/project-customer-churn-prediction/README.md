# Month 2 Project — Customer Churn Prediction

## Objective
Take a customer dataset and build an ML model that predicts whether a customer is likely to churn (leave the company), exposed via a prediction API.

## Core Requirements
1. Explore and clean dataset (handle missing values, encode categories, scale features).
2. Train and compare multiple ML algorithms (e.g., Logistic Regression, Decision Tree, Random Forest).
3. Evaluate with Confusion Matrix, Precision, Recall, F1 Score, and ROC-AUC.
4. Save the trained model (`joblib`).
5. Build a FastAPI endpoint `/predict` that accepts customer features and returns churn prediction + probability.
