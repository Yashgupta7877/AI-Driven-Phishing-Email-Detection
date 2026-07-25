import streamlit as st
import joblib
import re
import string
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download NLTK data
nltk.download("stopwords")
nltk.download("wordnet")
nltk.download("omw-1.4")

# Load model and vectorizer
model = joblib.load("../model/best_model.pkl")
vectorizer = joblib.load("../model/vectorizer.pkl")

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

# Cleaning function
def clean_text(text):

    text = text.lower()

    text = re.sub(r'http\\S+|www\\S+', '', text)

    text = re.sub(r'<.*?>', '', text)

    text = re.sub(r'\\d+', '', text)

    text = text.translate(str.maketrans('', '', string.punctuation))

    text = re.sub(r'\\s+', ' ', text).strip()

    words = []

    for word in text.split():

        if word not in stop_words:

            words.append(lemmatizer.lemmatize(word))

    return " ".join(words)


st.title("📧 AI-Driven Phishing Email Detection")

st.write("Enter an email below to check whether it is Legitimate or Phishing.")

email = st.text_area("Email Text")

if st.button("Detect"):

    cleaned = clean_text(email)

    vector = vectorizer.transform([cleaned])

    prediction = model.predict(vector)[0]

    if prediction == 1:

        st.error("🚨 Phishing Email Detected")

    else:

        st.success("✅ Legitimate Email")