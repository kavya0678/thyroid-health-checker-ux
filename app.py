import streamlit as st
import numpy as np
import joblib

st.set_page_config(page_title="Thyroid Health Checker", page_icon="🩺", layout="centered")

model = joblib.load("thyroid_model.pkl")

# ---- Header ----
st.markdown(
    """
    <div style="text-align:center; padding: 10px 0 20px 0;">
        <h1 style="margin-bottom:0;">🩺 Thyroid Health Checker</h1>
        <p style="color:#5A6B72; font-size:16px;">
            Get an estimate of your thyroid function based on your lab values,
            with personalized lifestyle guidance.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.info("⚠️ This tool provides general estimates and is not a medical diagnosis. Please consult a doctor for confirmation.")

st.markdown("<br>", unsafe_allow_html=True)

# ---- Input Section ----
st.markdown("### 📋 Enter your test values")

col1, col2, col3 = st.columns(3)
with col1:
    tsh = st.number_input("TSH (mIU/L)", min_value=0.0, max_value=50.0, value=2.5, step=0.1)
    st.caption("Normal: 0.4 – 4.0")
with col2:
    t3 = st.number_input("T3 (ng/mL)", min_value=0.0, max_value=10.0, value=1.4, step=0.1)
    st.caption("Normal: 0.8 – 2.0")
with col3:
    tt4 = st.number_input("Total T4 (µg/dL)", min_value=0.0, max_value=200.0, value=8.0, step=0.5)
    st.caption("Normal: 5.0 – 12.0")

st.markdown("<br>", unsafe_allow_html=True)
predict_btn = st.button("Check My Result", type="primary", use_container_width=True)

# ---- Recommendations data ----
recommendations = {
    "Hyperthyroidism": {
        "summary": "Your levels suggest an overactive thyroid (Hyperthyroidism).",
        "color": "#FFF4E5", "border": "#E8A33D", "icon": "🔺",
        "diet": "Reduce iodine-rich foods (iodized salt, seaweed), limit caffeine, ensure adequate calcium & vitamin D.",
        "exercise": "Favor gentle activity like walking, yoga, or swimming. Avoid intense workouts until levels stabilize.",
        "lifestyle": "Prioritize stress management and consistent sleep.",
    },
    "Hypothyroidism": {
        "summary": "Your levels suggest an underactive thyroid (Hypothyroidism).",
        "color": "#E8F0FE", "border": "#4A7FC1", "icon": "🔻",
        "diet": "Ensure adequate iodine (dairy, eggs, fish), increase fiber intake, limit large raw servings of soy/cruciferous vegetables.",
        "exercise": "Regular moderate cardio (walking, cycling) and light strength training to support metabolism.",
        "lifestyle": "Keep medication timing consistent if prescribed, and monitor energy levels and weight.",
    },
    "Normal": {
        "summary": "Your thyroid levels appear within the normal range.",
        "color": "#EAF7EE", "border": "#4CAF7D", "icon": "✅",
        "diet": "Maintain a balanced diet with adequate iodine and nutrients.",
        "exercise": "Continue regular physical activity as part of a healthy routine.",
        "lifestyle": "Keep up with routine health checkups.",
    },
}

# ---- Result Section ----
if predict_btn:
    input_data = np.array([[tsh, t3, tt4]])
    prediction = model.predict(input_data)[0]

    if isinstance(prediction, (int, np.integer)):
        label_map = {0: "Hyperthyroidism", 1: "Hypothyroidism", 2: "Normal"}
        prediction = label_map[int(prediction)]

    rec = recommendations[prediction]

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div style="background-color:{rec['color']}; border-left: 6px solid {rec['border']};
                    padding: 20px 24px; border-radius: 10px; margin-bottom: 16px;">
            <h3 style="margin-top:0;">{rec['icon']} {prediction}</h3>
            <p style="font-size:15px; color:#333;">{rec['summary']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("#### 🍽️ Diet")
    st.write(rec["diet"])
    st.markdown("#### 🏃 Exercise")
    st.write(rec["exercise"])
    st.markdown("#### 🌙 Lifestyle")
    st.write(rec["lifestyle"])

    st.caption("This guidance is general and educational. Please consult a healthcare professional for a personalized plan.")