#📊 Student Performance Analysis - Exploratory Data Analysis (EDA)

## Project Overview

This project performs Exploratory Data Analysis (EDA) on the Students Performance Dataset to identify trends, patterns, relationships, and factors influencing student academic performance. The analysis includes data exploration, visualization, statistical testing, and outlier detection using Python.

---

## Objectives

* Explore dataset structure and data types
* Detect missing values and duplicate records
* Analyze score distributions
* Identify trends and patterns
* Perform correlation analysis
* Validate assumptions through hypothesis testing
* Detect anomalies and outliers

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* SciPy
* Visual Studio Code
* GitHub

---

## Dataset Information

The dataset contains 1000 student records and 8 features.

### Features

| Feature                     | Description            |
| --------------------------- | ---------------------- |
| Gender                      | Student gender         |
| Race/Ethnicity              | Student group          |
| Parental Level of Education | Parent education level |
| Lunch                       | Lunch category         |
| Test Preparation Course     | Completion status      |
| Math Score                  | Mathematics score      |
| Reading Score               | Reading score          |
| Writing Score               | Writing score          |

---

## Data Quality Assessment

### Missing Values

* No missing values were found in the dataset.

### Duplicate Records

* No duplicate records were detected.

---

# Visualizations

## 1. Math Score Distribution

This histogram shows the distribution of mathematics scores among students.

![Math Distribution](images/math_distribution.png)

---

## 2. Reading Score Distribution

This histogram illustrates how reading scores are distributed.

![Reading Distribution](images/reading_distribution.png)

---

## 3. Writing Score Distribution

This histogram displays the distribution of writing scores.

![Writing Distribution](images/writing_distribution.png)

---

## 4. Gender Distribution

Comparison of male and female student counts.

![Gender Distribution](images/gender_distribution.png)

---

## 5. Gender vs Math Score

Analysis of mathematics performance based on gender.

![Gender Math](images/gender_math.png)

---

## 6. Gender vs Reading Score

Comparison of reading performance by gender.

![Gender Reading](images/gender_reading.png)

---

## 7. Gender vs Writing Score

Comparison of writing performance by gender.

![Gender Writing](images/gender_writing.png)

---

## 8. Test Preparation Course Analysis

Impact of test preparation course completion on mathematics scores.

![Test Preparation](images/testprep_math.png)

---

## 9. Parental Education Analysis

Relationship between parental education level and student mathematics scores.

![Parental Education](images/parental_education_math.png)

---

## 10. Lunch Type Analysis

Comparison of mathematics scores across lunch categories.

![Lunch Analysis](images/lunch_math.png)

---

## 11. Correlation Heatmap

Correlation among Mathematics, Reading, and Writing scores.

![Correlation Heatmap](images/correlation_heatmap.png)

---

## 12. Pairplot Analysis

Relationship between all numerical variables.

![Pairplot](images/pairplot.png)

---

## 13. Outlier Detection

Boxplot used to identify potential outliers.

![Outliers](images/outliers.png)

---

## Statistical Analysis

### Hypothesis Testing

**Null Hypothesis (H₀):**
Test preparation course has no significant impact on mathematics scores.

**Alternative Hypothesis (H₁):**
Test preparation course significantly impacts mathematics scores.

An Independent T-Test was performed to validate the hypothesis.

---

## Key Findings

* The dataset contains 1000 student records.
* No missing values were detected.
* No duplicate records were found.
* Female students generally performed better in reading and writing.
* Students who completed the test preparation course achieved higher scores.
* Reading and writing scores show a strong positive correlation.
* A few outliers were identified in the score distributions.
* The dataset is suitable for further predictive analytics and machine learning applications.

---

## Project Structure

CodeAlpha_StudentPerformanceEDA/

├── data/

│ └── StudentsPerformance.csv

├── images/

│ ├── math_distribution.png

│ ├── reading_distribution.png

│ ├── writing_distribution.png

│ ├── correlation_heatmap.png

│ └── ...

├── student_eda.py

├── requirements.txt

└── README.md

---

## How to Run

```bash
pip install -r requirements.txt
python student_eda.py
```

## Author

Ramya Sri Pichuka ✨

CodeAlpha Data Analytics Internship Project
