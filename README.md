# Phishing Email Detection System

A Machine Learning based cybersecurity project that detects whether an email is **Phishing** or **Safe** based on its textual content.

This project was developed as part of an internship project and demonstrates the use of Natural Language Processing (NLP) and Machine Learning for email security analysis.

---

## 🚀 Project Overview

Phishing emails are fraudulent messages designed to trick users into revealing sensitive information such as passwords, banking details, or login credentials.

This project uses a Machine Learning model to analyze email text and classify it into two categories:

- 🔴 **Phishing Email**
- 🟢 **Safe Email**

The system also provides the prediction confidence and model performance using a confusion matrix.

---

## ✨ Key Features

- 📧 Phishing email detection
- 🤖 Machine Learning based classification
- 📝 Text-based email analysis
- 🔤 TF-IDF feature extraction
- 📊 Accuracy and classification report
- 📈 Confusion matrix visualization
- 🎯 Prediction confidence
- 🖥️ User-friendly graphical interface
- 🧹 Clear input functionality
- 📋 Interactive prediction results

---

## 🧠 Technologies Used

- **Python**
- **Pandas**
- **Scikit-learn**
- **TF-IDF Vectorization**
- **Logistic Regression**
- **Matplotlib**
- **Seaborn**
- **Joblib**
- **CustomTkinter**

---

## 📂 Project Structure

```text
Phishing-Email-Detection/
│
├── dataset/
│   └── phishing_emails.csv
│
├── model/
│   ├── phishing_model.pkl
│   └── confusion_matrix.png
│
├── screenshots/
│
├── train_model.py
├── predict.py
├── gui.py
├── requirements.txt
└── README.md