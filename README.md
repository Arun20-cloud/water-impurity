💧 Water Impurity Detection Tool

A Streamlit-based water quality screening application that combines rule-based analysis, machine learning, and image processing to estimate potential water contamination risks.

The Water Impurity Detection Tool provides an interactive interface for evaluating water using three key parameters — pH, Total Dissolved Solids (TDS), and turbidity. It combines threshold-based risk assessment with a Random Forest classifier trained on synthetically generated data and optionally estimates turbidity from an uploaded water-sample image.

✨ Key Features

Feature

Description

🧪 Water Parameter Analysis

Evaluate pH, TDS, and turbidity through an interactive interface.

🤖 Machine Learning Prediction

Uses a Random Forest Classifier to predict whether a sample is safe or contaminated.

🚨 Rule-Based Risk Detection

Checks water parameters against predefined thresholds and generates risk alerts.

📷 Image-Based Turbidity Estimation

Uses OpenCV image processing to estimate turbidity from an uploaded JPG/PNG image.

📊 Parameter Visualization

Displays the current pH, TDS, and turbidity values using a bar chart.

💡 Recommendations

Provides basic recommendations based on the calculated risk level.

⚡ Cached ML Model

Streamlit resource caching prevents unnecessary model retraining during app interaction.

🖥️ Interactive Web Interface

Built with Streamlit for a simple browser-based experience.

🧠 How It Works

The application follows a multi-stage analysis workflow:

                    💧 Water Sample
                          │
             ┌────────────┴────────────┐
             │                         │
             ▼                         ▼
      🧪 Manual Inputs          📷 Sample Image
      pH / TDS / Turbidity            │
             │                        ▼
             │                 OpenCV Processing
             │                        │
             │                        ▼
             │               Estimated Turbidity
             └────────────┬───────────┘
                          │
                          ▼
                 🔍 Water Analysis
                          │
             ┌────────────┴────────────┐
             │                         │
             ▼                         ▼
       🚨 Rule-Based             🤖 ML Prediction
          Analysis               Random Forest
             │                         │
             └────────────┬────────────┘
                          ▼
                  📊 Detection Results
                          │
             ┌────────────┼────────────┐
             ▼            ▼            ▼
          Risk Level    ML Status   Visualization
                          │
                          ▼
                   💡 Recommendation

🧪 Parameters Analyzed

pH

The application evaluates pH against the configured range:

6.5 ≤ pH ≤ 8.5

Values outside this range generate a High Risk alert.

TDS

Total Dissolved Solids are evaluated using:

TDS ≤ 500 ppm

Values above 500 ppm generate a High Risk alert.

Turbidity

Turbidity is evaluated using:

Turbidity ≤ 1 NTU

Values above 1 NTU generate a Medium Risk alert.

⚠️ These thresholds are implemented directly in the application logic and are intended for screening purposes. The tool is not a substitute for laboratory water-quality testing or regulatory certification.

🤖 Machine Learning

The application uses a Random Forest Classifier from Scikit-learn.

Training Data

The current implementation generates a synthetic dataset containing:

pH

TDS

Turbidity

Contamination label

The dataset contains 1,000 synthetic samples with a configured distribution of approximately:

🟢 70% safe

🔴 30% contaminated

The data is split into:

80% → Training
20% → Testing

The model uses:

RandomForestClassifier
n_estimators = 100
random_state = 42

The test-set accuracy is calculated and displayed within the Streamlit application.

📷 Image Processing

The application optionally accepts:

.jpg

.png

The uploaded image is processed using OpenCV.

The current image-processing pipeline:

Uploaded Image
      ↓
RGB → Grayscale Conversion
      ↓
Calculate Mean Pixel Brightness
      ↓
Normalize Brightness
      ↓
Estimate Turbidity

The implementation uses mean grayscale brightness as a proxy and scales the result to an approximate 0–5 NTU range.

🏗️ Technology Stack

Frontend / Application

🐍 Python

🎈 Streamlit

Data & Machine Learning

🧮 NumPy

🐼 Pandas

🤖 Scikit-learn

🌲 Random Forest Classifier

Computer Vision

👁️ OpenCV

🖼️ Pillow

Visualization

📊 Matplotlib

📁 Project Structure

The current repository contains a lightweight Streamlit application:

water-impurity-main/
│
├── app.py              # Main Streamlit application
└── README.md           # Project documentation

⚙️ Installation

1. Clone the repository

git clone <YOUR_REPOSITORY_URL>
cd water-impurity-main

2. Create a virtual environment

Windows

python -m venv venv
venv\Scripts\activate

macOS / Linux

python3 -m venv venv
source venv/bin/activate

3. Install dependencies

pip install streamlit numpy pandas scikit-learn opencv-python matplotlib pillow

▶️ Run the Application

Start the Streamlit server:

streamlit run app.py

Streamlit will provide a local URL, typically:

http://localhost:8501

Open the URL in your browser to launch the application.

🖥️ Using the Application

Step 1 — Enter Water Parameters

Provide:

pH Level

TDS (ppm)

Turbidity (NTU)

Step 2 — Upload an Image (Optional)

Upload a JPG or PNG water-sample image.

The application estimates turbidity from the image and uses that estimate when performing the analysis.

Step 3 — Detect Impurities

Click:

🔍 Detect Impurities

Step 4 — Review Results

The application presents:

🚨 Rule-based alerts

📌 Overall risk level

🤖 ML-based prediction

📊 Parameter visualization

💡 Recommendations

📊 Detection Logic

The rule-based engine classifies risk using the following logic:

                    Start
                      │
                      ▼
                  Check pH
                      │
             ┌────────┴────────┐
             │                 │
          Outside            Within
          6.5–8.5            range
             │                 │
             ▼                 │
         High Risk             │
                               ▼
                          Check TDS
                               │
                      ┌────────┴────────┐
                      │                 │
                   >500 ppm          ≤500 ppm
                      │                 │
                      ▼                 │
                  High Risk             │
                                        ▼
                                Check Turbidity
                                        │
                               ┌────────┴────────┐
                               │                 │
                             >1 NTU            ≤1 NTU
                               │                 │
                               ▼                 ▼
                          Medium Risk           Safe

If multiple conditions trigger alerts, the application reports the highest applicable risk level according to its current logic.

🔬 Project Highlights

This project demonstrates practical implementation of:

🐍 Python application development

🤖 Machine learning classification

🌲 Random Forest modeling

👁️ Computer vision with OpenCV

📊 Data processing with Pandas and NumPy

📈 Data visualization with Matplotlib

🖥️ Interactive application development with Streamlit

🚨 Rule-based decision systems

🧪 Synthetic dataset generation

⚡ Model caching for interactive applications

🚀 Future Enhancements

Potential improvements include:

📡 Integration with real-time water-quality sensors

🗄️ Training on validated real-world water-quality datasets

🧠 Model comparison and hyperparameter optimization

📷 More robust computer-vision-based turbidity estimation

📈 Historical water-quality tracking

📊 Interactive dashboards and trend analysis

🔐 User authentication and sample history

☁️ Cloud deployment

🧪 Integration with laboratory test results

📱 Mobile-friendly interface

🔔 Automated alerts for high-risk samples

⚠️ Important Note

This application is a software-based screening and educational tool. Its machine-learning model is currently trained using synthetically generated data, and the image-based turbidity calculation is an approximate estimation method.

Results should not be interpreted as certified measurements of drinking-water safety. For decisions involving public health or drinking-water safety, use appropriately calibrated instruments and certified laboratory testing.

👨‍💻 Project

Water Impurity Detection Tool

Built using Python, Machine Learning, Computer Vision, and Streamlit.

⭐ If you find this project useful, consider giving the repository a star!
