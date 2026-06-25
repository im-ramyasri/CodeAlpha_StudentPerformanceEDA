# ==========================================
# STUDENT PERFORMANCE DATASET - EDA PROJECT
# CodeAlpha Task 2: Exploratory Data Analysis
# ==========================================

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

# Set visualization style
sns.set(style="whitegrid")

# ------------------------------------------
# LOAD DATASET
# ------------------------------------------

df = pd.read_csv("data/StudentsPerformance.csv")

print("\n========== FIRST 5 ROWS ==========\n")
print(df.head())

# ------------------------------------------
# DATASET OVERVIEW
# ------------------------------------------

print("\n========== DATASET SHAPE ==========\n")
print(df.shape)

print("\n========== COLUMN NAMES ==========\n")
print(df.columns)

print("\n========== DATA TYPES ==========\n")
print(df.dtypes)

print("\n========== DATASET INFO ==========\n")
print(df.info())

print("\n========== STATISTICAL SUMMARY ==========\n")
print(df.describe())

# ------------------------------------------
# MISSING VALUES
# ------------------------------------------

print("\n========== MISSING VALUES ==========\n")
print(df.isnull().sum())

# ------------------------------------------
# DUPLICATE VALUES
# ------------------------------------------

print("\n========== DUPLICATE RECORDS ==========\n")
print("Duplicates:", df.duplicated().sum())

# ------------------------------------------
# UNIQUE VALUES IN CATEGORICAL COLUMNS
# ------------------------------------------

print("\n========== UNIQUE VALUES ==========\n")

categorical_cols = df.select_dtypes(include='object').columns

for col in categorical_cols:
    print(f"\n{col}")
    print(df[col].value_counts())

# ------------------------------------------
# HISTOGRAMS OF SCORES
# ------------------------------------------

plt.figure(figsize=(12, 5))

df['math score'].hist(alpha=0.7, bins=20)
plt.title('Math Score Distribution')
plt.xlabel('Math Score')
plt.ylabel('Frequency')
plt.savefig("images/math_distribution.png")
plt.show()

plt.figure(figsize=(12, 5))

df['reading score'].hist(alpha=0.7, bins=20)
plt.title('Reading Score Distribution')
plt.xlabel('Reading Score')
plt.ylabel('Frequency')
plt.savefig("images/reading_distribution.png")
plt.show()

plt.figure(figsize=(12, 5))

df['writing score'].hist(alpha=0.7, bins=20)
plt.title('Writing Score Distribution')
plt.xlabel('Writing Score')
plt.ylabel('Frequency')
plt.savefig("images/writing_distribution.png")
plt.show()

# ------------------------------------------
# GENDER DISTRIBUTION
# ------------------------------------------

plt.figure(figsize=(6, 4))
sns.countplot(x='gender', data=df)
plt.title('Gender Distribution')
plt.savefig("images/gender_distribution.png")
plt.show()

# ------------------------------------------
# GENDER VS SCORES
# ------------------------------------------

plt.figure(figsize=(8, 5))
sns.boxplot(x='gender', y='math score', data=df)
plt.title('Gender vs Math Score')
plt.savefig("images/gender_math.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(x='gender', y='reading score', data=df)
plt.title('Gender vs Reading Score')
plt.savefig("images/gender_reading.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(x='gender', y='writing score', data=df)
plt.title('Gender vs Writing Score')
plt.savefig("images/gender_writing.png")
plt.show()

# ------------------------------------------
# TEST PREPARATION ANALYSIS
# ------------------------------------------

plt.figure(figsize=(8, 5))
sns.boxplot(
    x='test preparation course',
    y='math score',
    data=df
)
plt.title('Test Preparation vs Math Score')
plt.savefig("images/testprep_math.png")
plt.show()

# ------------------------------------------
# PARENTAL EDUCATION ANALYSIS
# ------------------------------------------

plt.figure(figsize=(12, 6))
sns.boxplot(
    x='parental level of education',
    y='math score',
    data=df
)
plt.xticks(rotation=45)
plt.title('Parental Education vs Math Score')
plt.savefig("images/parental_education_math.png")
plt.show()

# ------------------------------------------
# LUNCH TYPE ANALYSIS
# ------------------------------------------

plt.figure(figsize=(8, 5))
sns.boxplot(
    x='lunch',
    y='math score',
    data=df
)
plt.title('Lunch Type vs Math Score')
plt.savefig("images/lunch_math.png")
plt.show()

# ------------------------------------------
# CORRELATION ANALYSIS
# ------------------------------------------

scores = df[['math score',
             'reading score',
             'writing score']]

correlation = scores.corr()

print("\n========== CORRELATION MATRIX ==========\n")
print(correlation)

plt.figure(figsize=(8, 6))
sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)
plt.title('Correlation Heatmap')
plt.savefig("images/correlation_heatmap.png")
plt.show()

# ------------------------------------------
# PAIRPLOT
# ------------------------------------------

sns.pairplot(scores)
plt.savefig("images/pairplot.png")
plt.show()

# ------------------------------------------
# OUTLIER DETECTION
# ------------------------------------------

plt.figure(figsize=(10, 6))
sns.boxplot(data=scores)
plt.title('Outlier Detection')
plt.savefig("images/outliers.png")
plt.show()

# ------------------------------------------
# IQR METHOD
# ------------------------------------------

print("\n========== OUTLIER COUNT ==========\n")

for col in scores.columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower) |
        (df[col] > upper)
    ]

    print(f"{col}: {len(outliers)} outliers")

# ------------------------------------------
# HYPOTHESIS TESTING
# ------------------------------------------

print("\n========== HYPOTHESIS TEST ==========\n")

completed = df[
    df['test preparation course'] == 'completed'
]['math score']

not_completed = df[
    df['test preparation course'] == 'none'
]['math score']

t_stat, p_value = ttest_ind(
    completed,
    not_completed
)

print("T-Statistic:", round(t_stat, 4))
print("P-Value:", p_value)

if p_value < 0.05:
    print(
        "\nResult: Reject H0\n"
        "Test preparation course significantly affects math scores."
    )
else:
    print(
        "\nResult: Fail to Reject H0\n"
        "No significant difference found."
    )

# ------------------------------------------
# AVERAGE SCORES
# ------------------------------------------

print("\n========== AVERAGE SCORES ==========\n")

print("Average Math Score:",
      round(df['math score'].mean(), 2))

print("Average Reading Score:",
      round(df['reading score'].mean(), 2))

print("Average Writing Score:",
      round(df['writing score'].mean(), 2))

# ------------------------------------------
# TOP PERFORMERS
# ------------------------------------------

df['average_score'] = (
    df['math score'] +
    df['reading score'] +
    df['writing score']
) / 3

print("\n========== TOP 10 STUDENTS ==========\n")

print(
    df.sort_values(
        by='average_score',
        ascending=False
    ).head(10)
)

# ------------------------------------------
# PROJECT SUMMARY
# ------------------------------------------

print("\n========== PROJECT SUMMARY ==========\n")

print("""
1. Dataset successfully loaded and explored.
2. No major missing values detected.
3. No duplicate records found.
4. Strong positive correlation among scores.
5. Students completing test preparation scored better.
6. Some outliers were identified.
7. Female students generally performed better in reading and writing.
8. Dataset is clean and suitable for further analysis.
""")