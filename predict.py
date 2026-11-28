
import pandas as pd
import joblib

model = joblib.load("models/huntington_disease_pipeline.pkl")

def predict_stage(input_data):
    input_df = pd.DataFrame([input_data])
    prediction = model.predict(input_df)
    return prediction[0]
