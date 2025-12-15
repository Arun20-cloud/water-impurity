import streamlit as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import cv2
import matplotlib.pyplot as plt
from PIL import Image
import io
# Function to generate synthetic dataset for ML training
def generate_synthetic_data(n_samples=1000):
    np.random.seed(42)
    data = {
        'pH': np.random.uniform(4, 10, n_samples),
        'TDS': np.random.uniform(0, 1000, n_samples),
        'turbidity': np.random.uniform(0, 5, n_samples),
        'contaminated': np.random.choice([0, 1], n_samples, p=[0.7, 0.3])  # 70% safe, 30% unsafe
    }
    df = pd.DataFrame(data)
    return df
# Train ML model on synthetic data
@st.cache_resource  # Cache to avoid retraining on every run
def train_ml_model():
    df = generate_synthetic_data()
    X = df[['pH', 'TDS', 'turbidity']]
    y = df['contaminated']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    accuracy = accuracy_score(y_test, model.predict(X_test))
    st.write(f"ML Model Accuracy on Test Data: {accuracy:.2f}")  # Display in app
    return model

# Rule-based detection function
def detect_impurities(pH, TDS, turbidity):
    alerts = []
    risk_level = "Safe"
    if pH < 6.5 or pH > 8.5:
        alerts.append("pH out of safe range (6.5-8.5). Possible acidity/basicity issue.")
        risk_level = "High Risk"
    if TDS > 500:
        alerts.append("TDS > 500 ppm. High dissolved solids; may indicate salinity or pollution.")
        risk_level = "High Risk"
    if turbidity > 1:
        alerts.append("Turbidity > 1 NTU. Water is cloudy; possible suspended particles or contamination.")
        risk_level = "Medium Risk"
    if not alerts:
        alerts.append("All parameters within safe limits.")
    return alerts, risk_level

# Image processing for turbidity estimation
def estimate_turbidity_from_image(image):
    # Convert to grayscale and calculate mean brightness as proxy for turbidity
    gray = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2GRAY)
    turbidity = gray.mean() / 255 * 5  # Scale to 0-5 NTU range (rough estimate)
    return turbidity
# Streamlit App
def main():
    st.title("Water Impurities Detection Tool")
    st.write("A software-based tool to detect water impurities using inputs, image analysis, and ML. Based on WHO standards.")
    # Train/load ML model
    model = train_ml_model()
    # User Inputs
    st.header("Input Parameters")
    col1, col2, col3 = st.columns(3)
    with col1:
        pH = st.slider("pH Level", 0.0, 14.0, 7.0, step=0.1)
    with col2:
        TDS = st.number_input("TDS (ppm)", 0, 2000, 200, step=10)
    with col3:
        turbidity_manual = st.slider("Turbidity (NTU)", 0.0, 5.0, 0.5, step=0.1)

         # Image Upload for Turbidity
    st.subheader("Optional: Upload Water Sample Image for Turbidity Estimation")
    uploaded_file = st.file_uploader("Choose an image (JPG/PNG)", type=["jpg", "png"])
    turbidity_image = None
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)
        turbidity_image = estimate_turbidity_from_image(image)
        st.write(f"Estimated Turbidity from Image: {turbidity_image:.2f} NTU")
        # Use image turbidity if provided, else manual
        turbidity = turbidity_image if turbidity_image is not None else turbidity_manual
    else:
        turbidity = turbidity_manual
    # Detection Button
    if st.button("Detect Impurities"):
        # Rule-based detection
        alerts, risk_level = detect_impurities(pH, TDS, turbidity)
        
        # ML Prediction
        input_data = np.array([[pH, TDS, turbidity]])
        ml_prediction = model.predict(input_data)[0]
        ml_risk = "Unsafe (Contaminated)" if ml_prediction == 1 else "Safe"
         # Display Results
        st.header("Detection Results")
        st.subheader("Rule-Based Alerts")
        for alert in alerts:
            st.write(f"- {alert}")
        st.write(f"**Overall Risk Level:** {risk_level}")
        
        st.subheader("ML-Based Risk Prediction")
        st.write(f"Predicted Status: {ml_risk}")
        
        # Visualization
        st.subheader("Parameter Visualization")
        fig, ax = plt.subplots()
        params = ['pH', 'TDS', 'Turbidity']
        values = [pH, TDS, turbidity]
        ax.bar(params, values, color=['blue', 'green', 'orange'])
        ax.set_ylabel('Value')
        ax.set_title('Current Water Parameters')
        st.pyplot(fig)
        
        # Recommendations
        st.subheader("Recommendations")
        if risk_level == "High Risk" or ml_risk == "Unsafe (Contaminated)":
            st.write("⚠️ Do not drink this water. Consider boiling, filtration (e.g., activated carbon), or testing with certified labs.")
        else:
            st.write("✅ Water appears safe, but monitor regularly.")
            if __name__ == "__main__":
                main()