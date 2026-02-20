import pandas as pd 
import numpy as np

np.random.seed(42)

n = 100 #number of students

data = {
    "Name": [f"Student_{i}" for i in range(n)], #list of names
    "Age": np.random.randint(18, 25, n), #list of ages
    "Gender": np.random.choice(["Male", "Female"], n), #list of genders
    "Score": np.random.randint(50, 100, n), #list of scores
    "City": np.random.choice(["Delhi", "Mumbai", "Bangalore"], n), #list of cities
    "Attendance": np.random.randint(70, 100, n), #list of attendances
}
df = pd.DataFrame(data) #creating a dataframe

# -----------------------------
# Make data messy (real-world simulation)
# -----------------------------

# 1. Add missing values in City
df.loc[np.random.choice(df.index, 5), "City"] = None #adding missing values in city

# 2. Add missing values in Score
df.loc[np.random.choice(df.index, 5), "Score"] = np.nan #adding missing values in score

# 3. Add missing values in Attendance
df.loc[np.random.choice(df.index, 5), "Attendance"] = np.nan #adding missing values in attendance

# 4. add missing value in age
df.loc[np.random.choice(df.index , 5), "Age"] = np.nan #adding missing values in age

# 4. Create inconsistent city names
df["City"] = df["City"].replace({
    "Delhi": "delhi", #replacing delhi with delhi
    "Mumbai": "MUMBAI" #replacing mumbai with MUMBAI
})

# 5. Add duplicate rows
df = pd.concat([df, df.sample(3)], ignore_index=True) #adding duplicate rows

print("Messy data created")
print(df.head())
print(df.isnull().sum())
print(df.info())

# -----------------------------
# Handle Missing Values
# -----------------------------

# Fill missing City with mode
mode_city = df["City"].mode()[0]
df["City"] = df["City"].fillna(mode_city)

# Fill missing Score with mean
mean_score = df["Score"].mean()
df["Score"] = df["Score"].fillna(mean_score)

# Fill missing Attendance with mean
mean_attendance = df["Attendance"].mean()
df["Attendance"] = df["Attendance"].fillna(mean_attendance)

# Fill missing Age with mean
mean_age = df["Age"].mean()
df["Age"] = df["Age"].fillna(mean_age)

print("\nAfter handling missing values:")
print(df.isnull().sum())



# -----------------------------
# Clean Categorical Data
# -----------------------------

# Convert City to proper case
df["City"] = df["City"].str.title()

# Remove duplicates
df = df.drop_duplicates()

print("\nAfter cleaning categorical data:")
print(df.head())

# Create Pass/Fail column
df["Pass_Fail"] = np.where(
    (df["Score"] >= 60) & (df["Attendance"] >= 75),
    "Pass",
    "Fail"
)

# Create Age Group
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[18, 20, 22, 25],
    labels=["18-20", "21-22", "23-25"],
    right=False
)

print("\nAfter feature engineering:")
print(df.head())

# -----------------------------
# Save Clean Data
# -----------------------------

df.to_csv("clean_students.csv", index=False)
print("\nClean data saved to clean_students.csv")

print(df.info())
print(df.isnull().sum())

import matplotlib.pyplot as plt #importing matplotlib
import seaborn as sns #importing seaborn

# Score distribution
plt.figure() #creating a figure
sns.histplot(df["Score"], kde=True) #plotting a histogram
plt.title("Score Distribution") #adding a title
plt.show() #displaying the plot

# Pass/Fail count
plt.figure() #creating a figure
sns.countplot(x="Pass_Fail", data=df) #plotting a countplot
plt.title("Pass vs Fail") #adding a title
plt.show() #displaying the plot

# Average score by gender
plt.figure(figsize=(10,4))
sns.barplot(x="Gender", y="Score", data=df)
plt.title("Avg Score by Gender")
plt.show()

# Average score by city
plt.figure(figsize=(10,4))
sns.barplot(x="City", y="Score", data=df)
plt.title("Avg Score by City")
plt.show()

# Attendance vs Score
plt.figure(figsize=(10,4))
sns.scatterplot(x="Attendance", y="Score", data=df)
plt.title("Attendance vs Score")
plt.show()

# Pass/Fail by city
plt.figure(figsize=(10,4))
sns.countplot(x="City", hue="Pass_Fail", data=df)
plt.title("Pass/Fail by City")
plt.show()

# Age group vs score
plt.figure(figsize=(10,4))
sns.barplot(x="Age_Group", y="Score", data=df)
plt.title("Age Group vs Score")
plt.show()

# Age group vs pass/fail
plt.figure(figsize=(10,4))
sns.countplot(x="Age_Group", hue="Pass_Fail", data=df)
plt.title("Age Group vs Pass/Fail")
plt.show()

#correlation heatmap
correlation = df.corr(numeric_only=True)
sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()