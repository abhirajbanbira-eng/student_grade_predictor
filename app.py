import streamlit as st
import joblib
import pandas as pd


# Load trained model
model = joblib.load("models/student_performance_model.pkl")


# Page configuration
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)


# Title
st.title("🎓 Student Performance Predictor")

st.write(
    "Enter the student's academic information below "
    "to predict their expected grade."
)


# Input fields
weekly_study_hours = st.number_input(
    "Weekly Self-Study Hours",
    min_value=0.0,
    max_value=100.0,
    value=10.0,
    step=0.5
)

attendance = st.number_input(
    "Attendance Percentage",
    min_value=0.0,
    max_value=100.0,
    value=80.0,
    step=1.0
)

participation = st.number_input(
    "Class Participation",
    min_value=0.0,
    max_value=10.0,
    value=5.0,
    step=1.0
)


# Prediction button
if st.button("🔮 Predict Grade"):

    input_data = pd.DataFrame({
        "weekly_self_study_hours": [weekly_study_hours],
        "attendance_percentage": [attendance],
        "class_participation": [participation]
    })

    prediction = model.predict(input_data)

    st.success(f"🎯 Predicted Grade: {prediction[0]}")