import os
import streamlit as st
import pandas as pd
import joblib
from datetime import datetime

# Load trained pipeline
model = joblib.load("huntington_disease_pipeline.pkl")

st.title("Huntington's Disease Prediction")
st.write("Enter patient details below.")

# Patient inputs
age = st.number_input("Age", 30, 80, 55)
sex = st.selectbox("Sex", ["Male", "Female"])
family = st.selectbox("Family History", ["Yes", "No"])

cag = st.number_input("HTT CAG Repeat Length", 35, 80, 58)

motor = st.selectbox(
    "Motor Symptoms", ["Mild", "Moderate", "Severe"]
)

cognitive = st.selectbox(
    "Cognitive Decline", ["Mild", "Moderate", "Severe"]
)

chorea = st.number_input("Chorea Score", 0.0, 10.0, 5.0)
brain = st.number_input("Brain Volume Loss", 2.0, 8.5, 5.0)
capacity = st.number_input("Functional Capacity", 0, 100, 50)

mutation = st.selectbox(
    "Gene Mutation Type",
    ["Deletion", "Point Mutation", "Duplication", "Insertion"]
)

expression = st.number_input(
    "HTT Gene Expression Level", 0.1, 2.5, 1.3
)

aggregation = st.number_input(
    "Protein Aggregation Level", 0.1, 5.0, 2.5
)

# Prediction
if st.button("Predict Disease Stage"):

    input_data = pd.DataFrame([{
        "Age": age,
        "Sex": sex,
        "Family_History": family,
        "HTT_CAG_Repeat_Length": cag,
        "Motor_Symptoms": motor,
        "Cognitive_Decline": cognitive,
        "Chorea_Score": chorea,
        "Brain_Volume_Loss": brain,
        "Functional_Capacity": capacity,
        "Gene_Mutation_Type": mutation,
        "HTT_Gene_Expression_Level": expression,
        "Protein_Aggregation_Level": aggregation
    }])

    prediction = model.predict(input_data)[0]

    log_data = pd.DataFrame([{
        "Date": datetime.now(),
        "Prediction": prediction
    }])

    log_data.to_csv(
        "prediction_logs.csv",
        mode="a",
        header=not os.path.exists("prediction_logs.csv"),
        index=False
    )

    st.success(f"Predicted Disease Stage: {prediction}")

    st.warning(
        "Educational demonstration only. "
        "This prediction is not a medical diagnosis."
    )
