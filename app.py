import json

import joblib
import pandas as pd
import streamlit as st

from labels import CATEGORY_LABELS

st.set_page_config(page_title="Student Dropout Early Warning", page_icon="🎓", layout="wide")


@st.cache_resource
def load_artifacts():
    model = joblib.load("model/dropout_pipeline.joblib")
    with open("model/metadata.json") as f:
        return model, json.load(f)


model, meta = load_artifacts()
features = list(model.feature_names_in_)

if set(features) != set(meta["numeric"]) | set(meta["categorical"]):
    st.error("The form does not match the model features. Run the notebook again.")
    st.stop()

SEM = "Curricular_units_1st_sem_"
GROUPS = {
    "Personal and family": ["Age_at_enrollment", "Gender", "Marital_status", "Nacionality", "International", "Displaced",
                            "Educational_special_needs", "Mothers_qualification", "Fathers_qualification",
                            "Mothers_occupation", "Fathers_occupation"],
    "Admission": ["Course", "Daytime_evening_attendance", "Application_mode", "Application_order",
                  "Previous_qualification", "Previous_qualification_grade", "Admission_grade"],
    "Financial": ["Tuition_fees_up_to_date", "Debtor", "Scholarship_holder"],
    "First semester": [SEM + x for x in ["enrolled", "approved", "grade", "evaluations", "credited", "without_evaluations"]],
    "Economic indicators": ["Unemployment_rate", "Inflation_rate", "GDP"],
}

st.title("🎓 Jaya Jaya Institut")
st.subheader("Student Dropout Early Warning")
st.info("For students who have completed semester 1. This is a decision-support tool: "
        "academic staff should review each result before taking action.")

values = {}
with st.form("student_form"):
    for title, names in GROUPS.items():
        st.subheader(title)
        columns = st.columns(3)
        for i, name in enumerate(names):
            label = name.replace("Curricular_units_1st_sem_", "Units ").replace("_", " ")
            label = {"Units grade": "Average grade (0-20)", "Nacionality": "Nationality"}.get(label, label)
            with columns[i % 3]:
                if name in meta["categorical"]:
                    info = meta["categorical"][name]
                    values[name] = st.selectbox(label, info["options"], index=info["options"].index(info["default"]),
                                                format_func=lambda code, n=name: CATEGORY_LABELS[n][code])
                else:
                    info = meta["numeric"][name]
                    cast = int if info["integer"] else float
                    values[name] = st.number_input(label, min_value=cast(info["min"]), max_value=cast(info["max"]),
                                                   value=cast(info["default"]))
    submitted = st.form_submit_button("Predict dropout risk")

if submitted:
    if values[SEM + "approved"] > values[SEM + "enrolled"] + values[SEM + "credited"]:
        st.warning("Approved units are higher than enrolled units. Please check the input.")
    probability = model.predict_proba(pd.DataFrame([values])[features])[0, 1]
    st.metric("Dropout probability", f"{probability:.1%}")
    st.progress(float(probability))
    if probability >= meta["threshold"]:
        st.error("High risk: arrange academic and financial counselling.")
    elif probability >= meta["medium_threshold"]:
        st.warning("Medium risk: monitor progress during the next semester.")
    else:
        st.success("Low risk: continue regular academic support.")
