# MediCore – Diabetic Patient Readmission Analysis

## 1. Project Overview

MediCore is a data analysis project that focuses on understanding hospital readmission patterns among diabetic patients.

The main objective is to identify patients who were readmitted within 30 days and analyze how readmission patterns vary based on age and gender.

## 2. Project Objective

- Analyze diabetic patient hospital records.
- Identify patients readmitted within 30 days.
- Calculate the 30-day readmission rate.
- Analyze readmission patterns by age group and gender.
- Identify important findings from the dataset.

## 3. Dataset

**Dataset Name:** Diabetes 130-US Hospitals for Years 1999–2008

**Source:** UCI Machine Learning Repository

Dataset link: https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008

The dataset contains hospital encounter information related to diabetic patients.

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

## 5. Project Workflow

1. Import required Python libraries.
2. Load the cleaned dataset.
3. Understand the dataset using `info()` and `describe()`.
4. Check missing values and duplicate records.
5. Analyze patient readmission categories.
6. Calculate the 30-day readmission rate.
7. Perform age group analysis.
8. Perform gender analysis.
9. Apply Merge operation using Pandas.
10. Create Pivot Tables.
11. Visualize readmission patterns using Seaborn.
12. Generate project findings.
13. Save analysis results as CSV files.

## 6. Data Analysis Techniques

### Data Cleaning
- Handle missing values.
- Replace unknown values.
- Remove duplicate records.

### Analysis
- GroupBy analysis
- Age group analysis
- Gender analysis
- Readmission rate calculation

### Data Manipulation
- Pandas Merge
- Pivot Table
- Aggregation

### Data Visualization
- Count Plot
- Bar Plot
- Readmission comparison charts

## 7. Project Findings

The project identifies:

- Total hospital encounters.
- Number of patients readmitted within 30 days.
- Overall 30-day readmission rate.
- Most common readmission category.
- Age group with the highest 30-day readmission rate.

The findings are generated using Python code in the Jupyter Notebook.

## 8. Output Files

The project generates the following files:

- `cleaned_data.csv`
- `age_analysis.csv`
- `gender_analysis.csv`
- `readmission_pivot.csv`
- `merged_analysis.csv`

## 9. How to Run the Project

**Step 1:** Install the required libraries.

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

**Step 2:** Open the project folder in VS Code.

**Step 3:** Open Jupyter Notebook.

**Step 4:** Open `MediCore_Analysis.ipynb`.

**Step 5:** Run all cells from beginning to end.

## 10. Conclusion

This project provides an understanding of diabetic patient hospital readmission patterns using Python.

By analyzing age, gender, and readmission categories, the project helps identify patterns that may support better hospital planning and patient follow-up strategies.

---

**Project Name:** MediCore – Diabetic Patient Readmission Analysis

**Project Type:** Data Analytics

**Developed Using:** Python, Pandas, NumPy, Matplotlib, Seaborn and Jupyter Notebook