import streamlit as st
import pandas as pd
import joblib


# Page configuration
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)


# Load trained model
model = joblib.load("model/student_performance_model.joblib")


# Title
st.title("🎓 Student Performance Prediction")

st.write(
    "Enter the student's academic and personal information "
    "to predict the final score."
)


# Input section
st.header("📋 Student Information")


study_hours = st.number_input(
    "Study Hours",
    min_value=0.0,
    max_value=24.0,
    value=5.0,
    step=0.5
)


attendance = st.number_input(
    "Attendance (%)",
    min_value=0.0,
    max_value=100.0,
    value=80.0,
    step=1.0
)


previous_score = st.number_input(
    "Previous Score",
    min_value=0.0,
    max_value=100.0,
    value=70.0,
    step=1.0
)


assignment_score = st.number_input(
    "Assignment Score",
    min_value=0.0,
    max_value=100.0,
    value=75.0,
    step=1.0
)


sleep_hours = st.number_input(
    "Sleep Hours",
    min_value=0.0,
    max_value=24.0,
    value=7.0,
    step=0.5
)


participation = st.number_input(
    "Participation",
    min_value=0.0,
    max_value=10.0,
    value=7.0,
    step=1.0
)


# Prediction button
if st.button("🔮 Predict Final Score"):

    # Create input data
    input_data = pd.DataFrame({
        "study_hours": [study_hours],
        "attendance": [attendance],
        "previous_score": [previous_score],
        "assignment_score": [assignment_score],
        "sleep_hours": [sleep_hours],
        "participation": [participation]
    })


    # Make prediction
    prediction = model.predict(input_data)[0]


    # Keep score within 0-100
    prediction = max(0, min(100, prediction))


    # Display result
    st.success("Prediction completed successfully!")

    st.metric(
        label="Predicted Final Score",
        value=f"{prediction:.2f}"
    )


    # Performance category
    if prediction >= 90:
        category = "Excellent 🌟"
    elif prediction >= 75:
        category = "Very Good 👍"
    elif prediction >= 60:
        category = "Good 🙂"
    elif prediction >= 50:
        category = "Average 📚"
    else:
        category = "Needs Improvement 💪"


    st.info(f"Performance Category: **{category}**")


# Footer
st.markdown("---")

st.caption(
    "Student Performance Prediction | Codomax Digital Solutions Internship | Module 6"
)