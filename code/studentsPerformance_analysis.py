import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
df=pd.read_csv("C:/Users/Admin/Desktop/Project/project_2/dataset/StudentsPerformance.csv")
print(df.info())
print(df.describe())
df["average_score"]=(df["math score"]+df["reading score"]+df["writing score"])/3
def performance_level(score):
    if score< 60:
        return "low"
    elif score<80:
        return "medium"
    else:
        return "high"
df["performance_level"]=df["average_score"].apply(performance_level)
df.rename(columns={"race/ethnicity": "demographic_group","parental level of education":"parent_education","test preparation course":"test_prep"},inplace=True)
print(df.isnull().sum())
plt.hist(df["average_score"], bins=10)
plt.title("Distribution of Average Student Scores")
plt.xlabel("Average Score")
plt.ylabel("Number of Students")
plt.show()
print(df["performance_level"].value_counts())
print(df.groupby("test_prep")["average_score"].mean())
df.groupby("test_prep")["average_score"].mean().plot(kind="bar")
plt.title("Average Score by Test Preparation")
plt.ylabel("Average Score")
plt.show()
print(df.groupby("parent_education")["average_score"].mean().sort_values())
print(df[["math score","reading score","writing score"]].corr())
df.groupby("parent_education")["average_score"].mean().sort_values().plot(kind="bar")
plt.title("Average Student Score by Parental Education Level")
plt.xlabel("Parental Education")
plt.ylabel("Average Score")
plt.xticks(rotation=45)
plt.show()
print(df.head())