# Titanic Survival Prediction 🚢

## 📌 Project Overview

Titanic Survival Prediction is a machine learning project that predicts whether a passenger survived the Titanic disaster based on passenger-related information.

The project demonstrates a complete basic machine learning workflow, including data loading, data preprocessing, exploratory data analysis, model training, prediction, and evaluation.

---

## 🎯 Objectives

* Analyze the Titanic passenger dataset.
* Clean and preprocess the data.
* Handle missing values and unnecessary columns.
* Explore relationships between passenger features and survival.
* Build a machine learning classification model.
* Predict passenger survival.
* Evaluate the performance of the model.

---

## 📊 Dataset

The project uses the **Titanic passenger dataset**.

The dataset contains information such as:

* Passenger Age
* Sex
* Passenger Class
* Fare
* Number of Siblings/Spouses
* Number of Parents/Children
* Port of Embarkation
* Survival status

### Target Variable

`Survived`

* `0` → Did not survive
* `1` → Survived

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Jupyter Notebook
* Visual Studio Code

---

## 🔄 Project Workflow

```text
Dataset
   ↓
Data Loading
   ↓
Data Understanding
   ↓
Data Cleaning
   ↓
Exploratory Data Analysis
   ↓
Feature Preparation
   ↓
Model Training
   ↓
Model Prediction
   ↓
Model Evaluation
```

---

## 🧹 Data Preprocessing

The following preprocessing steps were performed:

1. Loaded the Titanic dataset using Pandas.
2. Inspected the dataset structure and data types.
3. Removed unnecessary columns.
4. Handled missing values.
5. Prepared the required features.
6. Divided the data into training and testing sets.
7. Prepared the data for machine learning.

---

## 🤖 Machine Learning Model

### Logistic Regression

Logistic Regression was used as the classification algorithm to predict whether a passenger survived.

The model learns the relationship between passenger characteristics and the target variable `Survived`.

### Model Performance

The model achieved approximately:

**Accuracy: 79.89%**

This indicates that the model correctly classified approximately 80% of the passenger records in the evaluation dataset.

---

## 📈 Results

The analysis demonstrates that passenger characteristics such as age, sex, passenger class, and fare can provide useful information for predicting survival.

The trained Logistic Regression model was able to predict survival with reasonable accuracy.

---

## 📁 Project Structure

```text
Titanic_Survival_Predictor/
│
├── dataset/
│   └── titanic.csv
│
├── notebooks/
│   └── Titanic_Survival_Prediction.ipynb
│
├── models/
│   └── logistic_regression_model.pkl
│
├── images/
│   └── screenshots/
│
├── first_project.py
├── visualization.py
├── predict_survival.py
├── README.md
└── requirements.txt
```

> Adjust the folder/file names above if your actual Titanic project uses different names.

---

## ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Titanic_Survival_Predictor.git
```

### 2. Open the project

```bash
cd Titanic_Survival_Predictor
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Python programs

```bash
python first_project.py
```

```bash
python visualization.py
```

```bash
python predict_survival.py
```

You can also open the Jupyter Notebook and run the cells sequentially.

---

## 📋 Requirements

The main Python libraries used in this project are:

```text
pandas
numpy
matplotlib
scikit-learn
jupyter
```

---

## 🚀 Future Improvements

The project can be improved by:

* Testing additional machine learning algorithms.
* Performing hyperparameter tuning.
* Improving feature engineering.
* Handling class imbalance.
* Adding more evaluation metrics.
* Creating an interactive web application.
* Deploying the model using Streamlit or Flask.

---

## 👩‍💻 Author

**Varshitha Bathula**

B.Tech – Computer Science and Engineering

---

## ⭐ Conclusion

The Titanic Survival Prediction project demonstrates how machine learning can be applied to a real-world historical dataset. It provides practical experience in data preprocessing, exploratory data analysis, classification, model evaluation, and Python-based machine learning.
