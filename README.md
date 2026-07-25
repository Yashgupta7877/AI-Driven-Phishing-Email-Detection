# AI-Driven Phishing Email Detection Using NLP

## 📌 Project Overview

This project detects whether an email is **Phishing** or **Legitimate** using Natural Language Processing (NLP) and Machine Learning.

The system preprocesses email text, converts it into numerical features using **TF-IDF**, and classifies emails using multiple machine learning algorithms. The best-performing model is deployed using **Streamlit** for real-time prediction.

---

## 🎯 Objectives

- Detect phishing emails automatically.
- Apply NLP techniques for text preprocessing.
- Compare multiple machine learning models.
- Deploy the best model as a web application.

---

## 📂 Dataset

Dataset Used:

**Phishing Email Dataset (Kaggle)**

Contains over **82,000** phishing and legitimate emails collected from multiple public sources.

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- NLTK
- Scikit-learn
- Matplotlib
- Seaborn
- WordCloud
- Streamlit
- Joblib

---

## 📊 Machine Learning Models

- Logistic Regression
- Multinomial Naive Bayes
- Random Forest
- Neural Network (MLPClassifier)

---

## 📈 Model Performance

| Model | Accuracy |
|--------|----------|
| Logistic Regression | 97.96% |
| Naive Bayes | 95.36% |
| Random Forest | **98.40%** |
| Neural Network | 97.81% |

**Best Model:** Random Forest

---

## ⚙ NLP Pipeline

1. Convert text to lowercase
2. Remove URLs
3. Remove HTML tags
4. Remove numbers
5. Remove punctuation
6. Remove stopwords
7. Lemmatization
8. TF-IDF Feature Extraction

---

## 📁 Project Structure

```
EMAIL_SPAM/
│
├── app/
│   └── app.py
│
├── Dataset/
│   └── phishing_email.csv
│
├── model/
│   ├── best_model.pkl
│   └── vectorizer.pkl
│
├── notebook/
│   └── phishing_detection.ipynb
│
├── output/
│
├── README.md
└── requirements.txt
```

---

## 🚀 Installation

Clone the repository

```bash
git clone <repository-url>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
cd app
streamlit run app.py
```

---

## 📱 Application Workflow

User Email

↓

Text Preprocessing

↓

TF-IDF Vectorization

↓

Random Forest Model

↓

Prediction

↓

Legitimate / Phishing

---

## 📌 Features

- Email text preprocessing
- TF-IDF feature extraction
- Multiple ML model comparison
- High accuracy (98.40%)
- Streamlit web application
- Real-time email classification

---

## 🔮 Future Improvements

- Deep Learning using LSTM/BERT
- Email attachment analysis
- URL reputation checking
- Browser extension
- Real-time email monitoring

---

## 👨‍💻 Author

Yash Gupta

B.Tech Student

AI-Driven Phishing Email Detection Using NLP