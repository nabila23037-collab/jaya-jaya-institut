# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding

### Permasalahan Bisnis

Jaya Jaya Institut is an educational institution that wants to improve student retention and reduce its dropout rate.

Based on the dataset analysis, 32.12% of students have dropped out, while 49.93% graduated and 17.95% are still enrolled. This indicates that student dropout is an important issue that requires attention.

The institution needs a way to identify students who may be at risk of dropping out so that appropriate support can be provided earlier.

### Cakupan Proyek

This project focuses on analyzing student data, identifying factors associated with dropout, and developing a machine learning model to predict dropout risk.

The project includes:

- Exploratory Data Analysis (EDA) to understand student characteristics and dropout patterns.
- Statistical analysis to examine relationships between student characteristics and dropout status.
- Data preprocessing, including categorical encoding, numerical scaling, and feature selection.
- Training and comparing Logistic Regression and Gradient Boosting models.
- Selecting an appropriate classification threshold using cross-validation.
- Predicting dropout risk for students who are still enrolled.
- Providing student data and prediction results for business monitoring through a dashboard.

The prediction is designed to be used at the end of the first semester. Therefore, second-semester information is excluded from the model to prevent future information leakage.

### Persiapan

**Dataset**

The dataset is obtained from [Students' Performance – Dicoding](https://github.com/dicodingacademy/dicoding_dataset/tree/main/students_performance).

It contains 4,424 student records and 37 columns covering demographic information, academic background, financial conditions, academic performance, and student status.

**Data preparation**

- Graduate and Dropout students are used as labeled data for model training.
- Enrolled students are separated and reserved for dropout-risk prediction.
- Second-semester features are excluded because the prediction is intended to be made at the end of the first semester.
- Categorical variables are encoded using One-Hot Encoding.
- Numerical variables are scaled using StandardScaler.
- Missing values are handled within the preprocessing pipeline.

**Machine learning**

Two classification algorithms are compared:

1. Logistic Regression as the baseline model.
2. Gradient Boosting as the comparison model.

Both models are tuned using stratified 5-fold cross-validation. Average Precision (PR-AUC) is used as the primary model-selection metric because identifying students at risk of dropout is the main objective.

Gradient Boosting is selected because it achieves the highest cross-validation Average Precision score.

## Business Dashboard

This project provides two tools to support student retention at Jaya Jaya Institut.

1. Metabase Dashboard

The Metabase dashboard provides an overview of:

Student status distribution.

Student status by age group.

Academic performance.

Financial indicators.

Predicted dropout risk distribution.

Students with high predicted dropout risk.

Predicted dropout risk by age group.
![Jaya Jaya Institut Student Performance Dashboard](nabila_hasna_rif'ati_Zmz2-dashboard-1.png)
![Jaya Jaya Institut Student Performance Dashboard](nabila_hasna_rif'ati_Zmz2-dashboard-2.png)
![Jaya Jaya Institut Student Performance Dashboard](nabila_hasna_rif'ati_Zmz2-dashboard-3.png)

2. Streamlit Early Warning System

The Streamlit application allows users to enter student information and receive:

Predicted dropout probability.

Dropout risk classification.

Recommended actions based on the predicted risk.

Live Application: https://jaya-jaya-institut-y5vlajvhhnroetka6vmd5a.streamlit.app/ 

The predictions are intended to support early intervention and should not be treated as confirmed dropout outcomes.

## Menjalankan Sistem Machine Learning

Follow these steps to run the machine learning application locally.

**1. Clone the repository**

```bash
git clone https://github.com/nabila23037-collab/jaya-jaya-institut.git
cd jaya-jaya-institut
```

**2. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**3. Ensure the required files are available**

The project requires the following files:

```text
jaya-jaya-institut/
├── app.py
├── data.csv
├── labels.py
├── notebook.ipynb
├── requirements.txt
├── model/
│   ├── dropout_pipeline.joblib
│   └── metadata.json
└── data/
    ├── students_dashboard.csv
    └── enrolled_predictions.csv
```

The dataset CSV files are excluded from this repository. Obtain the original dataset from the source linked above and run the notebook to generate the required prediction data and model artifacts. The model/ folder must be available before launching the application.

**4. Run the Streamlit application**

```bash
streamlit run app.py
```

**5. Open the application**

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## Conclusion

### Model Evaluation

Gradient Boosting achieves the best cross-validation Average Precision score of **0.9282**, slightly higher than Logistic Regression at **0.9268**.

On the test dataset, the selected Gradient Boosting model achieves:

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 0.905 |
| Precision | 0.8799 |
| Recall | 0.8768 |
| F1-Score | 0.8783 |
| ROC-AUC | 0.9555 |
| PR-AUC | 0.9511 |

The classification threshold is set to **0.49**, selected using out-of-fold predictions on the training data.

The model demonstrates good performance in identifying students who are at risk of dropping out. However, predictions should be used as decision-support information rather than as automatic decisions.

### Key Findings

The analysis identifies several factors associated with student dropout:

- **First-semester academic performance:** Students who dropped out had an average of 2.55 approved curricular units, compared with 6.23 among graduates.
- **Tuition payment status:** The dropout rate was 86.55% among students whose tuition fees were not up to date, compared with 24.74% among those whose fees were up to date.
- **Financial condition:** Students with outstanding debts had a dropout rate of 62.03%, compared with 28.28% among students without debts.
- **Scholarship status:** Scholarship holders had a lower dropout rate (12.19%) than students without scholarships (38.71%).

The model's permutation importance analysis also shows that the number of approved curricular units in the first semester is its most influential predictive feature.

These findings indicate associations and predictive patterns, not proof of causation.

### Rekomendasi Action Items

Based on the analysis and model results, the following actions are recommended:

1. **Monitor first-semester academic performance.** Identify students with a low number of approved curricular units and provide academic mentoring or additional learning support.

2. **Strengthen financial assistance.** Follow up with students who have outstanding tuition payments and consider flexible payment arrangements or financial counselling.

3. **Prioritize students with high predicted dropout risk.** Use the model's predictions to help academic staff identify students who may need early intervention.

4. **Provide continuous monitoring.** Review student progress regularly and update predictions when new academic information becomes available.

5. **Evaluate intervention effectiveness.** Track whether mentoring, financial assistance, and other support programs improve student retention over time.

The machine learning system is intended to help Jaya Jaya Institut make more informed decisions, improve student support, and reduce potential student dropout.
