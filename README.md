# Huntington's Disease Prediction

## Project Overview
This project uses Machine Learning to predict the disease stage of Huntington's Disease based on patient-related input features.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Machine Learning

## Project Files
- Huntington_Disease_Dataset.csv – Dataset
- app.py – Streamlit application
- huntington_disease_pipeline.pkl – Trained ML pipeline
- prediction_logs.csv – Prediction records
- requirements.txt – Required libraries

## Model Deployment
The application was deployed using Streamlit and Cloudflare Tunnel through Google Colab.

## How to Run
1. Install the required libraries:
   pip install -r requirements.txt

2. Run the application:
   streamlit run app.py

## Prediction Logging
Predictions are stored in prediction_logs.csv with their date and predicted disease stage.

## Disclaimer
This project is for educational demonstration only and is not a medical diagnostic tool.
