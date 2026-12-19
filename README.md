\# ✈️ Flight Price Prediction



A Machine Learning web application that predicts estimated flight ticket prices based on flight details using Random Forest Regression.



\## Project Overview



This project aims to estimate flight ticket prices based on various factors, including airline, source city, destination city, departure time, arrival time, number of stops, travel duration, flight class, and days remaining before departure.



The trained Machine Learning model is integrated into an interactive web application using Streamlit.



\## Technologies Used



\- Python

\- Pandas

\- NumPy

\- Scikit-learn

\- Random Forest Regressor

\- Streamlit

\- Joblib



\## Model Performance



| Metric | Result |

|---|---:|

| R² Score | 0.9850 |

| Mean Absolute Error | ₹1,075.63 |



\*Performance reported on the test dataset.\*



\## Features



\- Interactive flight details form.

\- Airline and city selection.

\- Departure and arrival time selection.

\- Flight class and stops selection.

\- Estimated flight price prediction.

\- Streamlit-based user interface.



\## Project Structure



```text

Flight-Price-Prediction/

├── app.py

├── random\_forest\_model.pkl

├── encoding.pkl

├── feature\_columns.pkl

├── requirements.txt

├── README.md

└── .gitignore

```



\## Installation and Usage



\### 1. Clone the repository



```bash

git clone YOUR\_REPOSITORY\_URL

```



\### 2. Navigate to the project directory



```bash

cd Flight-Price-Prediction

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Run the application



```bash

streamlit run app.py

```



\## Important Note



This application predicts estimated flight prices using patterns learned from historical training data. It does not fetch live airline fares or provide flight booking services.



\## Author



\*\*Shubham Kumar Rao\*\*





