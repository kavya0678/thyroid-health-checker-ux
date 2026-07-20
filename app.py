import streamlit as st
import numpy as np
import joblib

# Page config
st.set_page_config(page_title="Thyroid Health Checker", page_icon="🩺", layout="centered")

# Load model
model = joblib.load("thyroid_model.pkl")

# ---- Header ----
st.title("🩺 Thyroid Health Checker")
st.markdown(
    "This tool estimates thyroid function based on your lab test values "
    "and offers general lifestyle guidance based on the result."
)
st.info("⚠️ This is not a medical diagnosis. Please consult a doctor for confirmation and treatment.")

st.divider()

# ---- Input Section ----
st.subheader("Enter your test values")

col1, col2, col3 = st.columns(3)
with col1:
    tsh = st.number_input("TSH (mIU/L)", min_value=0.0, max_value=50.0, value=2.5, step=0.1)
    st.caption("Normal range: 0.4 – 4.0")
with col2:
    t3 = st.number_input("T3 (ng/mL)", min_value=0.0, max_value=10.0, value=1.4, step=0.1)
    st.caption("Normal range: 0.8 – 2.0")
with col3:
    tt4 = st.number_input("Total T4 (µg/dL)", min_value=0.0, max_value=200.0, value=8.0, step=0.5)
    st.caption("Normal range: 5.0 – 12.0")

predict_btn = st.button("Check My Result", type="primary")

# ---- Recommendations data ----
recommendations = {
    "Hyperthyroidism": {
        "summary": "Your levels suggest an overactive thyroid (Hyperthyroidism).",
        "diet": "Reduce iodine-rich foods (iodized salt, seaweed), limit caffeine, ensure adequate calcium & vitamin D.",
        "exercise": "Favor gentle activity like walking, yoga, or swimming. Avoid intense workouts until levels stabilize.",
        "lifestyle": "Prioritize stress management and consistent sleep.",
    },
    "Hypothyroidism": {
        "summary": "Your levels suggest an underactive thyroid (Hypothyroidism).",
        "diet": "Ensure adequate iodine (dairy, eggs, fish), increase fiber intake, limit large raw servings of soy/cruciferous vegetables.",
        "exercise": "Regular moderate cardio (walking, cycling) and light strength training to support metabolism.",
        "lifestyle": "Keep medication timing consistent if prescribed, and monitor energy levels and weight.",
    },
    "Normal": {
        "summary": "Your thyroid levels appear within the normal range.",
        "diet": "Maintain a balanced diet with adequate iodine and nutrients.",
        "exercise": "Continue regular physical activity as part of a healthy routine.",
        "lifestyle": "Keep up with routine health checkups.",
    },
}

# ---- Result Section ----
if predict_btn:
    input_data = np.array([[tsh, t3, tt4]])
    prediction = model.predict(input_data)[0]

    # Handle both string and numeric predictions
    if isinstance(prediction, (int, np.integer)):
        label_map = {0: "Hyperthyroidism", 1: "Hypothyroidism", 2: "Normal"}
        prediction = label_map[int(prediction)]

    rec = recommendations[prediction]
    st.divider()
    st.subheader("Your Result")

    if prediction == "Normal":
        st.success(f"✅ {rec['summary']}")
    else:
        st.warning(f"⚠️ {rec['summary']}")

    st.markdown("### Suggested Guidance")
    st.markdown(f"**🍽️ Diet:** {rec['diet']}")
    st.markdown(f"**🏃 Exercise:** {rec['exercise']}")
    st.markdown(f"**🌙 Lifestyle:** {rec['lifestyle']}")

    st.caption("This guidance is general and educational. Please consult a healthcare professional for a personalized plan.")