import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="Jaya Jaya Institut - Student Status Prediction",
    page_icon="🎓",
    layout="wide"
)

# Load trained model and preprocessor
model = joblib.load("models/best_model.pkl")
preprocessor = joblib.load("models/preprocessor.pkl")

# Application title
st.title("🎓 Jaya Jaya Institut")
st.subheader("Student Status Prediction System")

st.write(
    "This application helps the institution estimate student status "
    "based on demographic, academic, and financial information."
)

st.info(
    "This is a decision-support tool. Predictions should be reviewed "
    "by academic staff before taking any action."
)

# Student information input
st.header("Student Information")

with st.form("student_form"):

    st.subheader("Personal and Admission Information")

    col1, col2 = st.columns(2)

    with col1:
        marital_status = st.number_input("Marital Status", min_value=1, value=1)
        application_mode = st.number_input("Application Mode", min_value=1, value=1)
        application_order = st.number_input("Application Order", min_value=0, value=1)
        course = st.number_input("Course Code", min_value=1, value=1)
        daytime_evening_attendance = st.number_input(
            "Daytime/Evening Attendance", min_value=0, value=1
        )
        previous_qualification = st.number_input(
            "Previous Qualification", min_value=1, value=1
        )
        previous_qualification_grade = st.number_input(
            "Previous Qualification Grade", min_value=0.0, value=120.0
        )
        nationality = st.number_input("Nationality Code", min_value=1, value=1)
        admission_grade = st.number_input(
            "Admission Grade", min_value=0.0, value=120.0
        )
        age_at_enrollment = st.number_input(
            "Age at Enrollment", min_value=16, value=20
        )

    with col2:
        mothers_qualification = st.number_input(
            "Mother's Qualification", min_value=0, value=1
        )
        fathers_qualification = st.number_input(
            "Father's Qualification", min_value=0, value=1
        )
        mothers_occupation = st.number_input(
            "Mother's Occupation", min_value=0, value=0
        )
        fathers_occupation = st.number_input(
            "Father's Occupation", min_value=0, value=0
        )
        displaced = st.selectbox("Displaced", [0, 1])
        educational_special_needs = st.selectbox(
            "Educational Special Needs", [0, 1]
        )
        debtor = st.selectbox("Debtor", [0, 1])
        tuition_fees_up_to_date = st.selectbox(
            "Tuition Fees Up to Date", [0, 1]
        )
        gender = st.selectbox("Gender", [0, 1])
        scholarship_holder = st.selectbox("Scholarship Holder", [0, 1])
        international = st.selectbox("International Student", [0, 1])

    st.subheader("First Semester Academic Information")

    col3, col4 = st.columns(2)

    with col3:
        curricular_units_1st_sem_credited = st.number_input(
            "Credited Units", min_value=0, value=0
        )
        curricular_units_1st_sem_enrolled = st.number_input(
            "Enrolled Units", min_value=0, value=6
        )
        curricular_units_1st_sem_evaluations = st.number_input(
            "Evaluations", min_value=0, value=6
        )

    with col4:
        curricular_units_1st_sem_approved = st.number_input(
            "Approved Units", min_value=0, value=5
        )
        curricular_units_1st_sem_grade = st.number_input(
            "First Semester Grade", min_value=0.0, value=10.0
        )
        curricular_units_1st_sem_without_evaluations = st.number_input(
            "Units Without Evaluations", min_value=0, value=0
        )

    st.subheader("Economic Indicators")

    col5, col6 = st.columns(2)

    with col5:
        unemployment_rate = st.number_input(
            "Unemployment Rate", value=10.0
        )
        inflation_rate = st.number_input(
            "Inflation Rate", value=1.0
        )

    with col6:
        gdp = st.number_input("GDP", value=0.0)

    submitted = st.form_submit_button("Predict Student Status")

# Make prediction
if submitted:

    input_data = pd.DataFrame([{
        'Marital_status': marital_status,
        'Application_mode': application_mode,
        'Application_order': application_order,
        'Course': course,
        'Daytime_evening_attendance': daytime_evening_attendance,
        'Previous_qualification': previous_qualification,
        'Previous_qualification_grade': previous_qualification_grade,
        'Nacionality': nationality,
        'Mothers_qualification': mothers_qualification,
        'Fathers_qualification': fathers_qualification,
        'Mothers_occupation': mothers_occupation,
        'Fathers_occupation': fathers_occupation,
        'Admission_grade': admission_grade,
        'Displaced': displaced,
        'Educational_special_needs': educational_special_needs,
        'Debtor': debtor,
        'Tuition_fees_up_to_date': tuition_fees_up_to_date,
        'Gender': gender,
        'Scholarship_holder': scholarship_holder,
        'Age_at_enrollment': age_at_enrollment,
        'International': international,
        'Curricular_units_1st_sem_credited': curricular_units_1st_sem_credited,
        'Curricular_units_1st_sem_enrolled': curricular_units_1st_sem_enrolled,
        'Curricular_units_1st_sem_evaluations': curricular_units_1st_sem_evaluations,
        'Curricular_units_1st_sem_approved': curricular_units_1st_sem_approved,
        'Curricular_units_1st_sem_grade': curricular_units_1st_sem_grade,
        'Curricular_units_1st_sem_without_evaluations': curricular_units_1st_sem_without_evaluations,
        'Unemployment_rate': unemployment_rate,
        'Inflation_rate': inflation_rate,
        'GDP': gdp
    }])

    # Apply preprocessing
    processed_data = preprocessor.transform(input_data)

    # Predict student status
    prediction = model.predict(processed_data)[0]

    # Display result
    st.subheader("Prediction Result")

    if prediction == "Dropout":
        st.error("Predicted Status: Dropout")
        st.warning(
            "This student may require additional academic or financial support."
        )
    elif prediction == "Enrolled":
        st.info("Predicted Status: Enrolled")
    else:
        st.success("Predicted Status: Graduate")

    # Display class probabilities
    probabilities = model.predict_proba(processed_data)[0]

    probability_df = pd.DataFrame({
        "Student Status": model.classes_,
        "Probability": probabilities
    })

    st.subheader("Prediction Probabilities")
    st.bar_chart(
        probability_df.set_index("Student Status")
    )
