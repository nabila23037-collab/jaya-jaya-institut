-- Import data/students_dashboard.csv into PostgreSQL (e.g. Supabase) as table "students".

-- 1. KPI: total students
SELECT COUNT(*) FROM students;

-- 2. KPI: students and share per status
SELECT "Status", COUNT(*) AS students,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS percent
FROM students GROUP BY "Status";

-- 3-8. Dropout rate (%) per category. Make one chart for each column:
--      "Tuition_fees_up_to_date", "Debtor", "Scholarship_holder", "Age_group", "Course", "Application_mode"
SELECT "Tuition_fees_up_to_date" AS category, COUNT(*) AS students,
       ROUND(100.0 * AVG("is_dropout"), 2) AS dropout_rate
FROM students GROUP BY 1 ORDER BY dropout_rate DESC;
-- For Age_group, replace ORDER BY with:
-- ORDER BY CASE "Age_group" WHEN '<25' THEN 1 WHEN '25-34' THEN 2 WHEN '35-44' THEN 3 WHEN '45-54' THEN 4 ELSE 5 END

-- 9. Academic performance per status, semesters 1 and 2
SELECT "Status",
       AVG("Curricular_units_1st_sem_approved") AS approved_sem1,
       AVG("Curricular_units_2nd_sem_approved") AS approved_sem2,
       AVG("Curricular_units_1st_sem_grade") AS grade_sem1,
       AVG("Curricular_units_2nd_sem_grade") AS grade_sem2
FROM students GROUP BY "Status";

-- Filters: in each question add the line WHERE 1=1 [[AND {{course}}]] [[AND {{attendance}}]] after FROM students,
-- using Field Filter variables mapped to Course and Daytime_evening_attendance.
