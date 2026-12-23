import streamlit as st
import joblib
from pathlib import Path

st.set_page_config(page_title="SMS Spam Detector", page_icon="📩", layout="centered")

MODEL_PATH = Path(__file__).parent / "sms_spam_model.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

st.title("📩 SMS Spam Detector")
st.write("Enter an SMS message to check whether it is Spam or Normal (Ham).")

sms = st.text_area("Your SMS message", placeholder="Paste your SMS message here...", height=140)

if st.button("Check SMS", type="primary", use_container_width=True):
    if not sms.strip():
        st.warning("Please enter an SMS message first.")
    elif not MODEL_PATH.exists():
        st.error("Model file not found. Upload sms_spam_model.pkl to the same GitHub repository as app.py.")
    else:
        try:
            prediction = str(load_model().predict([sms])[0]).strip().lower()
            if prediction == "spam":
                st.error("🚨 SPAM MESSAGE")
                st.write("Be careful. Avoid suspicious links and never share personal information.")
            elif prediction in ("ham", "normal", "not spam"):
                st.success("✅ NORMAL MESSAGE (HAM)")
            else:
                st.info(f"Model prediction: {prediction}")
        except Exception as error:
            st.error(f"Prediction error: {error}")

st.divider()
st.caption("Built with Python, Streamlit and Machine Learning.")
st.caption("Predictions are estimates and may not always be correct.")
