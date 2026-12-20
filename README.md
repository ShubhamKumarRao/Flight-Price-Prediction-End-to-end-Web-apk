# ✈️ Flight Price Prediction

An end-to-end Machine Learning project that predicts estimated flight ticket prices based on flight details using a Random Forest Regressor. The trained model is integrated into an interactive web application built with Streamlit.

**🚀 Live Application:** https://flight-price-predictor-2026.streamlit.app/

## 📌 Project Overview

Flight ticket prices vary depending on several factors, such as airline, departure city, destination, travel duration, departure time, number of stops, and days remaining before departure.

The objective of this project is to build a Machine Learning model that learns patterns from historical flight data and predicts estimated ticket prices based on user-provided flight information.

The trained model is deployed through a Streamlit web application, allowing users to generate predictions through an interactive interface.

## 🎯 Project Objectives

- Analyze factors influencing flight ticket prices.
- Perform data preprocessing and feature engineering.
- Apply categorical encoding and prepare model-ready features.
- Train and compare regression algorithms.
- Evaluate model performance using appropriate regression metrics.
- Deploy the optimized model through a web application.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Random Forest Regressor
- Joblib
- Streamlit
- Git and GitHub

## ⚙️ Machine Learning Workflow

1. Data Loading and Exploration
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Categorical Encoding
6. Model Training
7. Model Evaluation
8. Model Optimization
9. Model Serialization
10. Streamlit Application Development
11. Deployment using Streamlit Community Cloud

## 🤖 Model Development

Multiple regression models were explored during development, including:

- Linear Regression
- Random Forest Regressor

The Random Forest Regressor was selected for the final application based on its predictive performance.

The final optimized model uses:

| Parameter | Value |
|---|---:|
| n_estimators | 20 |
| max_depth | 30 |

## 📊 Model Performance

Final Random Forest model performance on the test dataset:

| Evaluation Metric | Result |
|---|---:|
| R² Score | 0.98477 |
| Mean Absolute Error (MAE) | ₹1,088.46 |
| Training Score | 0.99723 |
| Testing Score | 0.98477 |

The final model achieved an R² score of approximately 98.48%, with an average absolute prediction error of approximately ₹1,088.46 on the test dataset.

## 🌐 Web Application Features

- Interactive flight details input form.
- Airline selection.
- Source and destination city selection.
- Departure and arrival time selection.
- Flight class selection.
- Number of stops selection.
- Estimated flight price prediction.
- User-friendly Streamlit interface.

  ## 🖥️ Application Screenshots

### Home Page
![Flight Price Prediction Home Page](screenshots/home_page.png)

### Flight Details Input
![Flight Details Input Form](screenshots/input_form.png)

### Prediction Result
![Flight Price Prediction Result](screenshots/prediction_result.png)

## 📁 Project Structure

```text
Flight_Price_Prediction_App/
│
├── app.py
├── Flight Price Prediction Project.ipynb
├── random_forest_model_small.pkl
├── encoding.pkl
├── feature_columns.pkl
├── requirements.txt
├── README.md
├── .gitignore
└── .gitattributes
```

## 🚀 Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/ShubhamKumarRao/Flight-Price-Prediction-End-to-end-Web-apk.git
```

### 2. Navigate to the project directory

```bash
cd Flight-Price-Prediction-End-to-end-Web-apk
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

## ⚠️ Important Disclaimer

This application predicts estimated flight ticket prices using patterns learned from historical training data. It does not fetch real-time airline fares and does not provide flight booking services.

Actual ticket prices may differ depending on airline availability, demand, booking time, and other market conditions.

## 👨‍💻 Author

**Shubham Kumar Rao**

Machine Learning | Python | SQL | Data Analytics

GitHub: https://github.com/ShubhamKumarRao

---

⭐ If you find this project interesting, feel free to explore the repository and try the live application.
