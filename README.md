# Student Performance Analysis

## Project Overview
This project performs data cleaning and exploratory data analysis (EDA) on student performance data to understand the factors affecting academic results.

## Dataset Features
- Name
- Age
- Gender
- Score
- City
- Attendance

Real-world issues simulated:
- Missing values
- Duplicate rows
- Inconsistent city names

## Data Processing
- Handled missing values using mean and mode
- Standardized categorical values
- Removed duplicates

## Feature Engineering
- Pass_Fail (Score ≥ 60 and Attendance ≥ 75)
- Age_Group categories

## Analysis Performed
- Score distribution
- Pass vs Fail comparison
- Average score by Gender and City
- Attendance vs Score relationship
- Correlation heatmap

## Files
- `student_analysis.ipynb` – Full analysis notebook  
- `student_analysis.html` – HTML report  
- `clean_students.csv` – Clean dataset  
- `data.py` – Data generation & preprocessing  

## Tools Used
Python, Pandas, NumPy, Matplotlib, Seaborn
