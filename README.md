# 🎓 Student Performance Prediction

A Machine Learning project that predicts a student's final score based on academic and personal factors.

This project was developed as part of the Codomax Digital Solutions Internship – Module 6: Final AI & ML Project.

## 📌 Project Overview

Student performance can be influenced by several factors such as study time, attendance, previous academic performance, assignment scores, sleep, and participation.

This project uses Machine Learning to predict a student's final score based on these factors.

## 🎯 Objectives

- Analyze student performance data
- Perform data cleaning and exploratory data analysis
- Identify relationships between different features
- Train a Machine Learning regression model
- Predict final student scores
- Build an interactive Streamlit web application

## 📊 Dataset Features

The dataset contains the following features:

| Feature | Description |
|---|---|
| study_hours | Number of hours spent studying |
| attendance | Student attendance percentage |
| previous_score | Previous academic score |
| assignment_score | Assignment score |
| sleep_hours | Average sleep hours |
| participation | Classroom participation score |
| final_score | Final examination score |

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

## 🤖 Machine Learning Workflow

The project follows these steps:

1. Load the dataset
2. Explore the dataset
3. Check for missing values
4. Perform exploratory data analysis
5. Select input features and target variable
6. Train the Machine Learning model
7. Evaluate the model
8. Save the trained model using Joblib
9. Build a Streamlit application
10. Generate predictions from user input

## 📈 Input Features

The Streamlit application accepts:

- Study Hours
- Attendance
- Previous Score
- Assignment Score
- Sleep Hours
- Participation

The application then predicts the student's final score.

## 🌐 Streamlit Application

The project includes an interactive web application where users can enter student information and receive a predicted final score.

Example:

**Predicted Final Score:** 75.99

**Performance Category:** Very Good 👍

## 📁 Project Structure

```text
codomax-module6-student-performance-prediction/
│
├── data/
│   └── student_data.csv
│
├── model/
│   └── student_performance_model.joblib
│
├── notebooks/
│   └── student_performance_analysis.ipynb
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
└── .gitignore