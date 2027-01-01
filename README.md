# 🎓 EDU.AI – Student Performance Prediction

An AI-powered Student Performance Prediction system built using Machine Learning and Python. EDU.AI analyzes student academic data and predicts final grades based on previous academic performance and other factors.

## 🚀 Project Overview

EDU.AI is a machine learning project designed to predict students' final mathematics grades using academic and personal information.

The project uses a Random Forest Regression model and provides an interactive dashboard built with Streamlit.

## ✨ Features

- 🏠 **Dashboard:** Displays student statistics and academic overview.
- 📊 **Student Analytics:** Visualizes grade distribution and student performance.
- 🤖 **AI Predictions:** Predicts final student grades using machine learning.
- 📈 **Model Evaluation:** Displays model performance metrics.
- 🎓 **Smart Education:** Provides general learning suggestions based on dataset insights.
- 📋 **Data Visualization:** Presents academic insights through interactive charts.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Matplotlib

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Regressor

**Input Features:**
- School
- Gender
- Age
- Study Time
- Previous Failures
- Absences
- First Period Grade (G1)
- Second Period Grade (G2)

**Target:** Final Grade (G3)

## 📊 Model Performance

The model was evaluated using the following metrics:

| Metric | Result |
|---|---:|
| MAE | 1.00 |
| RMSE | 1.66 |
| R² Score | 0.87 |

*These are results from the current train-test split. They are evaluation metrics, not a guarantee of prediction accuracy.*

## 📂 Project Structure

```text
Student-Performance-Prediction/
│
├── app.py
├── train_model.py
├── student-mat.csv
├── student_performance_model.pkl
├── model_metrics.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/aryamahabdi1575-ctrl/Student-Performance-Prediction.git
```

### 2. Open the project folder

```bash
cd Student-Performance-Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📚 Dataset

This project uses the Student Performance dataset containing student academic information.

Dataset source: [UCI Machine Learning Repository – Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance)

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes. Predictions are estimates and should not be used as the sole basis for academic decisions.

## 👩‍💻 Author

**Arya Mahabdi**

GitHub: [aryamahabdi1575-ctrl](https://github.com/aryamahabdi1575-ctrl)

---

⭐ If you find this project interesting, feel free to explore the repository!
