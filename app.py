
import streamlit as st
import joblib
import pandas as pd
import numpy as np

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Flight Price Prediction",
    page_icon="✈️",
    layout="wide"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main page */
.stApp {
    background-color: #f3f6fb;
}

/* Main heading */
h1 {
    color: #102a43 !important;
    text-align: center;
    font-size: 42px !important;
    font-weight: 800 !important;
    padding-top: 15px;
}

/* Subtitle */
.stApp p {
    color: #526579;
}

/* Form container */
div[data-testid="stForm"] {
    background-color: white;
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 5px 20px rgba(0,0,0,0.05);
}

/* Input labels */
label {
    color: #243b53 !important;
    font-weight: 600 !important;
}

/* Predict button */
div[data-testid="stFormSubmitButton"] button {
    background-color: #0875e1 !important;
    color: #ffffff !important;
    border-radius: 10px;
    height: 52px;
    font-size: 17px;
    font-weight: 700;
    border: none !important;
}

/* Force button text to remain white */
div[data-testid="stFormSubmitButton"] button p,
div[data-testid="stFormSubmitButton"] button span {
    color: #ffffff !important;
}

/* Button hover */
div[data-testid="stFormSubmitButton"] button:hover {
    background-color: #075bb0 !important;
    color: #ffffff !important;
}

/* Hero image */
div[data-testid="stImage"] img {
    border-radius: 18px;
}

/* Result and warning messages */
div[data-testid="stAlert"] {
    border-radius: 12px;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD SAVED ML FILES
# ==========================================

model = joblib.load('random_forest_model_small.pkl')
encoder = joblib.load('encoding.pkl')
feature_columns = joblib.load('feature_columns.pkl')


# ==========================================
# 4. WEBSITE HEADER
# ==========================================

st.title("✈️ Flight Price Prediction")

st.markdown(
    "<p style='text-align:center; font-size:18px;'>"
    "Predict your flight ticket price using Machine Learning"
    "</p>",
    unsafe_allow_html=True
)


# ==========================================
# 5. HERO IMAGE
# ==========================================

hero_image = (
    "https://images.unsplash.com/"
    "photo-1763979673662-0ae166967aeb"
    "?auto=format&fit=crop&w=1600&h=520&q=85"
)

st.image(
    hero_image,
    use_container_width=True
)

st.write("")


# ==========================================
# 6. FLIGHT INPUT FORM
# ==========================================

with st.form("flight_form"):

    st.subheader("Enter Your Flight Details")

    col1, col2 = st.columns(2)

    with col1:

        airline = st.selectbox(
            "Airline",
            ['AirAsia', 'Air_India', 'GO_FIRST',
             'Indigo', 'SpiceJet', 'Vistara']
        )

        source_city = st.selectbox(
            "Source City",
            ['Bangalore', 'Chennai', 'Delhi',
             'Hyderabad', 'Kolkata', 'Mumbai']
        )

        departure_time = st.selectbox(
            "Departure Time",
            ['Afternoon', 'Early_Morning', 'Evening',
             'Late_Night', 'Morning', 'Night']
        )

        stops = st.selectbox(
            "Number of Stops",
            ['one', 'two_or_more', 'zero']
        )

        duration = st.number_input(
            "Duration (hours)",
            min_value=0.1,
            max_value=100.0,
            value=2.0,
            step=0.1
        )

    with col2:

        destination_city = st.selectbox(
            "Destination City",
            ['Bangalore', 'Chennai', 'Delhi',
             'Hyderabad', 'Kolkata', 'Mumbai']
        )

        arrival_time = st.selectbox(
            "Arrival Time",
            ['Afternoon', 'Early_Morning', 'Evening',
             'Late_Night', 'Morning', 'Night']
        )

        flight_class = st.selectbox(
            "Class",
            ['Business', 'Economy']
        )

        days_left = st.number_input(
            "Days Left Before Departure",
            min_value=0,
            max_value=365,
            value=15
        )

    submitted = st.form_submit_button(
        "✈️ Predict Flight Price",
        use_container_width=True
    )


# ==========================================
# 7. PREDICTION LOGIC
# ==========================================

if submitted:

    if source_city == destination_city:

        st.warning(
            "Source City and Destination City cannot be the same."
        )

    else:

        # Create categorical input
        input_categorical = pd.DataFrame({
            'airline': [airline],
            'source_city': [source_city],
            'departure_time': [departure_time],
            'stops': [stops],
            'arrival_time': [arrival_time],
            'destination_city': [destination_city],
            'class': [flight_class]
        })

        # Encode categorical input
        encoded_categorical = encoder.transform(
            input_categorical
        )

        # Create numerical input
        numerical_input = np.array([
            [duration, days_left]
        ])

        # Combine features
        input_features = np.hstack(
            (numerical_input, encoded_categorical)
        )

        # Arrange features in training order
        input_features = pd.DataFrame(
            input_features,
            columns=feature_columns
        ).to_numpy()

        # Predict
        prediction = model.predict(input_features)[0]

        # Display result
        st.success(
            f"Estimated Flight Price: ₹{prediction:,.0f}"
        )


# ==========================================
# 8. FOOTER
# ==========================================

st.write("")

st.markdown(
    "<p style='text-align:center; color:#8091a5; "
    "font-size:13px;'>"
    "Flight Price Prediction | Powered by Machine Learning"
    "</p>",
    unsafe_allow_html=True
)
