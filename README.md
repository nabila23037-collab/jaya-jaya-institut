# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding

Jaya Jaya Institut is an educational institution that aims to improve student success and maintain the quality of its education. However, student dropout remains an important challenge because it can affect academic performance, institutional reputation, and operational efficiency.

To address this issue, this project uses historical student data to identify patterns associated with student dropout. Machine learning is applied to predict student outcomes, while a business dashboard provides management with an overview of student performance and outcomes.

The goal is to help Jaya Jaya Institut identify students who may be at risk of dropping out and develop appropriate early interventions.

### Permasalahan Bisnis

The business problems addressed in this project are:

1. The institution needs to identify students who are at risk of dropping out before they leave.
2. Management needs to understand the academic, financial, and demographic factors associated with student outcomes.
3. The institution lacks a data-driven approach to support early intervention and student retention.
4. Management needs a clear dashboard to monitor student status and academic performance.

### Cakupan Proyek

The project covers the following activities:

1. **Data Understanding:** Explore the student dataset and understand its features and target variable.
2. **Exploratory Data Analysis (EDA):** Identify patterns and relationships between student characteristics and academic outcomes.
3. **Data Preparation:** Clean and prepare the dataset, select relevant features, and split the data into training and testing sets.
4. **Model Development:** Build and compare three classification models:
   - Logistic Regression
   - Decision Tree
   - Random Forest
5. **Model Evaluation:** Evaluate model performance using accuracy, precision, recall, and F1-score.
6. **Model Deployment:** Save the selected model and develop a Streamlit application for student outcome prediction.
7. **Business Dashboard:** Develop a Metabase dashboard to monitor student outcomes, academic performance, and potential dropout indicators.

### Persiapan

**Sumber Data:**

The dataset used in this project is the *Predict Students' Dropout and Academic Success* dataset, containing 4,424 student records and 37 columns, including demographic, academic, financial, and student outcome information.

The target variable is `Status`, which consists of three categories:
- Graduate
- Dropout
- Enrolled

**Setup Environment:**

The project uses Python and the following libraries:

- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- joblib
- Streamlit

Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Run the Streamlit application locally:

```bash
python3 -m streamlit run app.py
```

## Business Dashboard

The business dashboard was developed using **Metabase** and connected to a PostgreSQL database containing the student dataset.

The dashboard helps management monitor student outcomes and identify patterns associated with dropout risk.

The dashboard includes the following visualizations:

1. **Total Students:** Displays the total number of students (4,424).
2. **Dropout Rate:** Shows the percentage of students who dropped out (32.12%).
3. **Student Status Distribution:** Compares the number of Graduate, Dropout, and Enrolled students.
4. **Average First-Semester Grade by Status:** Compares academic performance across student outcomes.
5. **Average Approved Courses by Status:** Shows the average number of approved courses for each student status.
6. **Student Status by Tuition Payment:** Examines student outcomes based on tuition payment status.
7. **Student Status by Scholarship:** Compares outcomes between scholarship holders and non-scholarship holders.
8. **Student Status by Age Group:** Examines student outcomes across different age groups.

**Dashboard Access:** The Metabase dashboard is currently available locally at `http://localhost:3000`. It requires the local Docker and Metabase environment to be running.

**Dashboard Screenshot:**

![Jaya Jaya Institut Student Performance Dashboard](nabila_hasna_rif'ati_Zmz2_dicoding-dashboard.png)

## Conclusion

Based on the exploratory data analysis, several patterns were identified:

1. Students who dropped out had a lower average number of approved courses in their first semester (2.55) compared to graduates (6.23).
2. Students whose tuition fees were not up to date had a substantially higher dropout proportion (86.55%) than those whose tuition fees were up to date (24.74%).
3. Students with outstanding debts had a higher dropout proportion (62.03%) compared to students without debts (28.28%).
4. Scholarship holders had a lower dropout proportion (12.19%) than non-scholarship holders (38.71%).

Three machine learning models were evaluated. Logistic Regression achieved the best overall test performance:

- Accuracy: 74.92%
- Weighted Precision: 73.27%
- Weighted Recall: 74.92%
- Weighted F1-score: 73.62%

Logistic Regression was selected as the final model because it achieved the highest test accuracy and weighted F1-score among the three models.

The model can support early identification of students who may need additional assistance. However, its predictions should be treated as decision-support information rather than definitive conclusions about individual students.

### Rekomendasi Action Items (Optional)

Based on the findings, Jaya Jaya Institut is recommended to:

- **Provide early academic support:** Monitor students with low first-semester grades or a low number of approved courses and offer additional academic assistance.
- **Strengthen financial assistance:** Identify students with outstanding tuition payments or debts and provide suitable payment arrangements or financial guidance.
- **Expand scholarship opportunities:** Evaluate opportunities to provide scholarships or financial aid to students who need additional support.
- **Implement an early warning system:** Use the machine learning model to help identify students who may be at risk of dropping out.
- **Monitor student progress regularly:** Use the Metabase dashboard to track student outcomes and evaluate the effectiveness of intervention programs.
- **Evaluate model performance periodically:** Retrain and assess the model using updated student data to maintain its reliability.
