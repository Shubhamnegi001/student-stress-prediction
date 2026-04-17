# 🎓 Student Stress Level Prediction

A Machine Learning project that predicts student stress levels based on lifestyle factors like study hours, sleep, physical activity, and GPA.

---
## 📸 App Preview

![App Screenshot](screenshot.png)


## 🚀 Live Demo
👉 https://student-stress-prediction-001.streamlit.app/

---

## 📌 Project Overview

This project aims to analyze student lifestyle data and predict stress levels using multiple machine learning models.

It also highlights an important real-world ML concept:
> ⚠️ Dataset bias and high separability can lead to misleadingly high accuracy.

---

## 📊 Features

- 📈 Exploratory Data Analysis (EDA)
- 🤖 Multiple ML Models:
  - Logistic Regression
  - Decision Tree
  - Random Forest
  - SVM
  - KNN
  - Naive Bayes
  - Gradient Boosting
  - XGBoost
- 🔁 Cross-validation for model evaluation
- ⚠️ Randomization test to detect dataset bias
- 🌐 Streamlit web app for real-time predictions

---

## 🧠 Key Insights

- 📚 Study hours strongly impact stress levels  
- 😴 Sleep and physical activity reduce stress  
- ⚠️ Dataset shows high separability (models reached ~100% accuracy)  
- 🔍 Random target testing revealed hidden dataset structure  

---

## 🛠️ Tech Stack

- Python 🐍
- Pandas, NumPy
- Scikit-learn
- XGBoost
- Matplotlib, Seaborn
- Streamlit

---

## 📂 Project Structure

Student-Stress-Prediction/
│
├── app.py
├── stress_model.pkl
├── student_lifestyle_dataset.csv
├── requirements.txt
├── README.md

---

## ⚙️ Installation & Run

### 1️⃣ Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/student-stress-prediction.git
cd student-stress-prediction

2️⃣ Install dependencies
pip install -r requirements.txt


3️⃣ Run the app

streamlit run app.py
🔮 How It Works
User inputs lifestyle parameters
Model processes inputs
Predicts stress level (Low / Moderate / High)
