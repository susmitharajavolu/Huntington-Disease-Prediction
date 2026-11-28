# Huntington's Disease Prediction

## 1. Project Overview
This project uses Machine Learning to predict the stage of Huntington's Disease based on patient-related features.

## 2. Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- Streamlit
- Joblib
- Machine Learning

## 3. Project Structure
- data/ – Dataset
- notebooks/ – Project notebooks
- src/preprocessing.py – Data preprocessing function
- train.py – Model training script
- predict.py – Prediction function
- models/ – Trained ML pipeline
- app/app.py – Streamlit application
- logs/ – Prediction logs and experiment tracking
- requirements.txt – Required libraries
- README.md – Project documentation

## 4. Model Details
- Algorithm: Random Forest Classifier
- Target: Disease_Stage
- Classes: Pre-Symptomatic, Early, Middle, Late
- Previously recorded accuracy: 25.36%

## 5. Model Deployment
The Streamlit application was deployed using Cloudflare Tunnel through Google Colab.
The tunnel URL is temporary and works while the runtime is active.

## 6. How to Run
Install the required libraries:

pip install -r requirements.txt

Run the application from the project folder:

streamlit run app/app.py

## 7. MLOps Practices
- GitHub version control
- Experiment tracking using experiment_tracking.csv
- Prediction logging using prediction_logs.csv
- Basic monitoring of prediction distribution

## 8. Results
The application accepts patient-related inputs and displays a predicted disease stage.
Prediction logs are stored for basic monitoring.

## 9. Disclaimer
This project is for educational demonstration only.
It is not a medical diagnostic tool and must not be used for clinical decisions.
