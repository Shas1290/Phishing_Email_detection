import streamlit as st
import joblib

# Load the trained model and vectorizer
model = joblib.load('phishing_model.pkl')
vectorizer = joblib.load('vectorizer.pkl')

st.title("📧 AI Phishing Detector")
st.write("Paste an email below to check if it's safe or a scam.")

email_text = st.text_area("Email Content:", height=200)

if st.button("Check Email"):
    if email_text:
        vec_text = vectorizer.transform([email_text])
        prediction = model.predict(vec_text)
        if prediction[0] == 1:
            st.error("🚨 PHISHING DETECTED! This email is dangerous.")
        else:
            st.success("✅ Safe Email. This looks legitimate.")
    else:
        st.warning("Please paste some text first.")