# project -2 ---Student Performance Analysis: An Exploratory Data Analysis (EDA) Approach---
This project performs Exploratory Data Analysis (EDA) on a student performance dataset to understand how factors such as parental education and test preparation impact academic scores. The focus is on data understanding, feature engineering, visualization, and insight generation rather than machine learning
# Student Performance Analysis (EDA)

## 📌 Project Overview
This project focuses on Exploratory Data Analysis (EDA) of student performance data to identify patterns and relationships between academic scores and background factors such as parental education and test preparation.

Instead of directly applying machine learning, this project emphasizes understanding the data, generating meaningful insights, and communicating results through clear visualizations.

---

## 🎯 Objectives
- Understand the structure and quality of the dataset
- Perform feature engineering to derive meaningful metrics
- Analyze student performance distributions
- Study the impact of test preparation and parental education
- Communicate insights using visual storytelling

---

## 📊 Dataset Information
- **Source:** Kaggle – Students Performance Dataset
- **Records:** 1000 students
- **Features:**
  - Gender
  - Demographic group (race/ethnicity)
  - Parental level of education
  - Lunch type
  - Test preparation course
  - Math score
  - Reading score
  - Writing score

---

## 🛠️ Tools & Libraries Used
- Python
- Pandas
- NumPy
- Matplotlib

---

## 🔧 Feature Engineering
The following new features were created:
- **Average Score:** Mean of math, reading, and writing scores
- **Performance Level:** Categorized students into:
  - Low (< 60)
  - Medium (60–79)
  - High (≥ 80)

---

## 📈 Exploratory Data Analysis

### 1️⃣ Performance Distribution
- Most students fall into the **medium performance** category
- Fewer students achieve high scores, indicating a performance concentration around the average

### 2️⃣ Test Preparation Impact
- Students who completed a test preparation course scored **~7.6 points higher on average**
- Test preparation provides a noticeable short-term performance boost

### 3️⃣ Parental Education Impact
- Student performance increases consistently with higher parental education levels
- The difference between the lowest and highest parental education levels exceeds **10 points**
- This suggests long-term academic environment plays a stronger role than short-term preparation

---

## 🧠 Key Insights
- Background factors such as parental education show a strong association with student performance
- Test preparation helps, but long-term educational environment has a greater impact
- Exploratory analysis provides valuable insights even without machine learning models

---

## 📁 Project Structure
Project-2-Student-Performance-EDA/
│
├── dataset/
│ └── StudentsPerformance.csv
│
├── code/
│ └── studentPerformance_analysis.py
│
├── plots/
│ └── histogram.png
| └── parental education impact.png
| └── test_prep vs average_score.png
│
├── README.md

---

## 🚀 Future Work
- Deeper statistical analysis
- Performance prediction using machine learning
- Feature interaction studies

---

## 👤 Author
**Shubham Vatare**  
B.Sc. (Voc.) Data Science & AI  
Learning data science by building and analyzing real-world projects