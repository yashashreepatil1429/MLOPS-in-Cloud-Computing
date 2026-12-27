import os

import streamlit as st
import requests

model_api_url = os.getenv("MODEL_API_URL", "http://localhost:8000").rstrip("/")

st.set_page_config(
    page_title="Student Placement Prediction",
    page_icon="🎓"
)

st.title("🎓 Student Placement Prediction")
st.write("Enter student details to predict placement status.")

cgpa = st.number_input("CGPA", 0.0, 10.0, 7.5)

tenth = st.number_input("10th Percentage", 0.0, 100.0, 75.0)

twelfth = st.number_input("12th Percentage", 0.0, 100.0, 75.0)

aptitude = st.slider("Aptitude Score", 0, 100, 70)

communication = st.slider(
    "Communication Score", 0, 100, 70
)

coding = st.slider("Coding Score", 0, 100, 70)

internship = st.selectbox("Internship", ["Yes", "No"])

projects = st.number_input(
    "Projects Completed", 0, 20, 2
)

certifications = st.number_input(
    "Certifications", 0, 20, 2
)

branch = st.selectbox(
    "Branch",
    ["CSE", "ISE", "ECE", "EEE", "MECH", "CIVIL"]
)

if st.button("Predict Placement"):

    student_data = {
        "cgpa": cgpa,
        "tenth_percentage": tenth,
        "twelfth_percentage": twelfth,
        "aptitude_score": aptitude,
        "communication_score": communication,
        "coding_score": coding,
        "internship": internship,
        "projects_completed": projects,
        "certifications": certifications,
        "branch": branch
    }

    try:
        response = requests.post(
            f"{model_api_url}/predict",
            json=student_data,
            timeout=10
        )

        response.raise_for_status()

        result = response.json()

        st.success(
            f"Prediction: {result['prediction']}"
        )

        st.metric(
            "Model probability",
            f"{result['model_probability']}%"
        )

    except requests.exceptions.RequestException as error:
        st.error(f"API error: {error}")