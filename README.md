# 🤖 AI Workforce Risk Classification

A machine learning project that predicts workforce displacement risk based on AI adoption and workforce-related indicators. The application uses a Logistic Regression model and an interactive Streamlit interface for real-time prediction.

---

## Project Overview

Artificial Intelligence is transforming industries and changing workforce demands. This project predicts the level of workforce displacement risk using AI adoption and workforce-related indicators.

The application allows users to enter workforce statistics and instantly predicts whether the displacement risk is **Low**, **Medium**, or **High**.

---

## Objectives

- Predict workforce displacement risk using Machine Learning.
- Build an interactive web application using Streamlit.
- Demonstrate a complete machine learning workflow from preprocessing to deployment.
- Provide an easy-to-use prediction interface.

---

## Dataset

The dataset contains AI and workforce-related features, including:

- AI Adoption Level
- AI Investment
- Automation Rate
- AI Skill Gap
- Workforce Size
- Reskilling Programs
- Female Workforce Percentage
- AI Wage Premium
- Job Displacement Statistics
- Industry and Country Information

**Target Variable**

- Workforce Risk Level (Low / Medium / High)

---

## Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Data Preprocessing
6. Model Training
7. Model Evaluation
8. Model Serialization using Pickle
9. Streamlit Deployment

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- Seaborn
- Pickle

---

## Project Structure

```text
AI-Workforce-Risk-Classification/
│
├── data/
├── images/
│   ├── home_page.png
│   ├── input_form.png
│   ├── high_risk.png
│   ├── medium_risk.png
│   └── low_risk.png
├── models/
│   └── best_model.pkl
├── notebook/
│   └── AI_Workforce_Risk_Classification.ipynb
├── app.py
├── requirements.txt
└── README.md
```

---

## Application Preview

### Home Page

![Home Page](images/home_page.png)

---

### Prediction Input Form

![Input Form](images/input_form.png)

---

### High Risk Prediction

![High Risk](images/high_risk.png)

---

### Medium Risk Prediction

![Medium Risk](images/medium_risk.png)

---

### Low Risk Prediction

![Low Risk](images/low_risk.png)

---

## Installation

Clone the repository

```bash
git clone https://github.com/manjugarg1/AI-Workforce-Risk-Classification.git
```

Go to the project folder

```bash
cd AI-Workforce-Risk-Classification
```

Install the required packages

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
streamlit run app.py
```

---

## Model Information

| Property | Value |
|----------|-------|
| Algorithm | Logistic Regression |
| Problem Type | Multi-class Classification |
| Saved Model | Pickle (.pkl) |
| Interface | Streamlit |

---

## Features

- Interactive Streamlit interface
- Real-time workforce risk prediction
- Clean and responsive UI
- Logistic Regression classifier
- Organized project structure
- Easy deployment

---

## Future Improvements

- Compare multiple machine learning models
- Improve prediction accuracy with hyperparameter tuning
- Add feature importance visualization
- Deploy using Docker or cloud services
- Connect to a live database for dynamic predictions

---

## Author

**Manju Garg**

B.Tech Computer Science Engineering (Artificial Intelligence & Machine Learning)

GitHub: https://github.com/manjugarg1

---

## License

This project was developed for educational and academic purposes.