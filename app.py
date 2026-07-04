import streamlit as st
import pandas as pd
import pickle
import numpy as np

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Burnout Predictor",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>
    /* Main background and fonts */
    .main {
        background-color: #f8fafc;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .stApp {
        background-color: #f8fafc;
    }
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }
    /* Headers */
    h1, h2, h3 {
        color: #0f172a;
    }
    .big-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1.1rem;
        color: #475569;
        margin-bottom: 1.5rem;
    }
    /* Result card */
    .result-card {
        background-color: #ffffff;
        border-radius: 16px;
        padding: 2rem 2.5rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.06);
        border: 1px solid #e9edf4;
        text-align: center;
        margin-top: 1rem;
    }
    .risk-label {
        font-size: 1.8rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    .risk-value {
        font-size: 3.2rem;
        font-weight: 700;
        letter-spacing: 0.5px;
    }
    .risk-low { color: #22c55e; }
    .risk-medium { color: #f59e0b; }
    .risk-high { color: #ef4444; }
    /* Progress bar for probabilities */
    .prob-bar {
        margin: 0.5rem 0;
    }
    .prob-label {
        display: flex;
        justify-content: space-between;
        font-size: 0.95rem;
        margin-bottom: 0.1rem;
    }
    /* Footer */
    .footer {
        margin-top: 3rem;
        text-align: center;
        color: #94a3b8;
        font-size: 0.85rem;
        border-top: 1px solid #e2e8f0;
        padding-top: 1.5rem;
    }
    /* Expander styling */
    .streamlit-expanderHeader {
        font-weight: 600;
        color: #1e293b;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- Load Models ----------------
@st.cache_resource
def load_artifacts():
    with open('model/model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('model/scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    with open('model/label_encoder.pkl', 'rb') as f:
        le = pickle.load(f)
    return model, scaler, le

try:
    model, scaler, le = load_artifacts()
except FileNotFoundError:
    st.error("Model artifacts not found. Please train the model first by running the notebooks.")
    st.stop()

# ---------------- Sidebar Inputs ----------------
st.sidebar.header("📊 Employee Metrics")
st.sidebar.markdown("Adjust the sliders and selectors below to match the employee's daily activity.")

with st.sidebar:
    day_type = st.selectbox("📅 Day Type", ["Weekday", "Weekend"], index=0)
    work_hours = st.slider("💼 Work Hours", min_value=0.0, max_value=16.0, value=8.0, step=0.5)
    screen_time = st.slider("🖥️ Screen Time (hours)", min_value=0.0, max_value=16.0, value=10.0, step=0.5)
    meetings = st.slider("📞 Meetings Count", min_value=0, max_value=15, value=3, step=1)
    breaks = st.slider("☕ Breaks Taken", min_value=0, max_value=10, value=3, step=1)
    after_hours = st.selectbox("🌙 After-Hours Work?", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
    sleep = st.slider("😴 Sleep Hours", min_value=0.0, max_value=12.0, value=7.0, step=0.5)
    completion = st.slider("✅ Task Completion Rate (%)", min_value=0.0, max_value=110.0, value=80.0, step=1.0)

# Convert day_type to numeric
day_type_num = 0 if day_type == "Weekday" else 1

# Prepare input array
input_features = np.array([[work_hours, screen_time, meetings, breaks,
                            after_hours, sleep, completion]]).reshape(1, -1)
input_scaled = scaler.transform(input_features)

# ---------------- Main Area ----------------
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown('<div class="big-title">🔥 Burnout Risk Predictor</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Predict the burnout risk level of a work‑from‑home employee based on daily metrics.</div>', unsafe_allow_html=True)

# Prediction button
if st.sidebar.button("🚀 Predict Burnout Risk", use_container_width=True):
    prediction = model.predict(input_scaled)
    risk_level = le.inverse_transform(prediction)[0]
    probabilities = model.predict_proba(input_scaled)[0]

    # Color & emoji
    if risk_level == "Low":
        color_class = "risk-low"
        emoji = "✅"
    elif risk_level == "Medium":
        color_class = "risk-medium"
        emoji = "⚠️"
    else:
        color_class = "risk-high"
        emoji = "🚨"

    # Display result card
    st.markdown(f"""
        <div class="result-card">
            <div class="risk-label">Predicted Burnout Risk</div>
            <div class="risk-value {color_class}">{emoji} {risk_level}</div>
        </div>
    """, unsafe_allow_html=True)

    # Probability bars
    st.subheader("📈 Confidence Levels")
    risk_classes = le.classes_
    for i, (cls, prob) in enumerate(zip(risk_classes, probabilities)):
        # Progress bar with custom styling
        col1, col2 = st.columns([1, 4])
        with col1:
            st.markdown(f"**{cls}**")
        with col2:
            st.progress(float(prob))
            st.caption(f"{prob*100:.1f}%")

    # Feature explanation expander
    with st.expander("ℹ️ What these metrics mean", expanded=False):
        st.markdown("""
        - **Work Hours**: Total hours worked in the day.
        - **Screen Time**: Hours spent in front of a screen.
        - **Meetings Count**: Number of meetings attended.
        - **Breaks Taken**: Number of short breaks during work.
        - **After-Hours Work**: Whether the employee worked outside normal hours (1=Yes, 0=No).
        - **Sleep Hours**: Hours of sleep the previous night.
        - **Task Completion Rate**: Percentage of tasks completed (can exceed 100% due to extra work).
        """)
else:
    # Initial state – show a placeholder
    st.markdown("""
        <div style="text-align: center; padding: 3rem 1rem; background-color: #ffffff; border-radius: 16px; border: 1px dashed #cbd5e1;">
            <p style="font-size: 1.5rem; color: #64748b;">👈 Adjust the metrics in the sidebar and click <strong>Predict</strong></p>
            <p style="color: #94a3b8;">This tool uses a Random Forest model trained on employee data.</p>
        </div>
    """, unsafe_allow_html=True)

# ---------------- Footer ----------------
st.markdown("""
    <div class="footer">
        Built with ❤️ using Streamlit & scikit-learn &bull; Model accuracy ~90%
    </div>
""", unsafe_allow_html=True)