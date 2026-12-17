import re
from pathlib import Path

import joblib
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "phishing_model.joblib"

st.set_page_config(page_title="AI Phishing Email Detector", page_icon="🛡️", layout="centered")

@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        return None
    return joblib.load(MODEL_PATH)

def inspect_indicators(subject: str, body: str):
    text = f"{subject}\n{body}"
    indicators = []
    patterns = [
        (r"\b(urgent|immediately|act now|within 24 hours|suspended|limited time)\b",
         "Urgency or pressure language"),
        (r"\b(verify your account|confirm your password|reset your password|update your payment)\b",
         "Request to verify credentials or payment details"),
        (r"\b(gift card|wire transfer| cryptocurrency|crypto payment)\b",
         "Unusual payment request"),
    ]
    for pattern, label in patterns:
        if re.search(pattern, text, flags=re.IGNORECASE):
            indicators.append(label)

    urls = re.findall(r"https?://[^\s<>\"']+|www\.[^\s<>\"']+", text, flags=re.IGNORECASE)
    if urls:
        indicators.append(f"Contains {len(urls)} URL(s) — inspect destinations carefully")
    if re.search(r"\b(password|one[- ]time code|OTP|PIN)\b", text, flags=re.IGNORECASE):
        indicators.append("Mentions sensitive authentication information")
    return indicators, urls

st.title("🛡️ AI Phishing Email Detector")
st.caption("A beginner SOC portfolio project using NLP and machine learning.")

st.info(
    "Educational demo: the model is trained on a small, synthetic example dataset. "
    "Treat its result as a triage signal, not proof that an email is safe or malicious."
)

model = load_model()
if model is None:
    st.error("Model not found. First run:  py train_model.py")
    st.stop()

subject = st.text_input("Email subject", placeholder="Example: Urgent: verify your account")
body = st.text_area("Email body", height=220, placeholder="Paste the email text here. Do not include real passwords, OTPs, or private information.")

if st.button("Analyze email", type="primary"):
    if not subject.strip() and not body.strip():
        st.warning("Enter an email subject or body first.")
    else:
        email_text = f"Subject: {subject}\n\n{body}"
        prediction = model.predict([email_text])[0]
        probabilities = model.predict_proba([email_text])[0]
        classes = list(model.classes_)
        phishing_probability = float(probabilities[classes.index("phishing")])
        indicators, urls = inspect_indicators(subject, body)

        st.subheader("Analysis result")
        if prediction == "phishing":
            st.error(f"Model assessment: POTENTIAL PHISHING — model score {phishing_probability:.0%}")
        else:
            st.success(f"Model assessment: LIKELY LEGITIMATE — phishing score {phishing_probability:.0%}")

        st.write("**Rule-based indicators**")
        if indicators:
            for item in indicators:
                st.warning(item)
        else:
            st.write("No simple indicators matched. This does not guarantee the email is safe.")

        if urls:
            st.write("**URLs found (not opened or visited):**")
            for url in urls:
                st.code(url)

        st.warning(
            "SOC analyst next steps: verify the sender through a trusted channel, "
            "inspect links safely in an approved sandbox, review email headers, and "
            "follow your organization's incident-response process. Never click a suspicious link."
        )
