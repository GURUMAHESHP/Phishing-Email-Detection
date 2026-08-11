import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# 1. File Paths
# ============================================================

DATASET_PATH = os.path.join(
    "dataset",
    "phishing_emails.csv"
)

MODEL_DIR = "model"

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "phishing_model.pkl"
)

CM_PATH = os.path.join(
    MODEL_DIR,
    "confusion_matrix.png"
)


# ============================================================
# 2. Load Dataset
# ============================================================

print("=" * 60)
print("        PHISHING EMAIL DETECTION MODEL")
print("=" * 60)

print("\nLoading dataset...")

data = pd.read_csv(DATASET_PATH)

print(f"Dataset loaded successfully.")
print(f"Total emails: {len(data)}")


# ============================================================
# 3. Basic Dataset Validation
# ============================================================

required_columns = ["email_text", "label"]

for column in required_columns:

    if column not in data.columns:

        raise ValueError(
            f"Required column '{column}' not found in dataset."
        )


# Remove empty rows

data = data.dropna(
    subset=["email_text", "label"]
)

# Convert text to string

data["email_text"] = data["email_text"].astype(str)

# Convert labels to lowercase

data["label"] = data["label"].str.lower().str.strip()


print("\nClass Distribution:")
print(data["label"].value_counts())


# ============================================================
# 4. Separate Features and Labels
# ============================================================

X = data["email_text"]

y = data["label"]


# ============================================================
# 5. Train/Test Split
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nDataset Split:")
print(f"Training samples: {len(X_train)}")
print(f"Testing samples : {len(X_test)}")


# ============================================================
# 6. Create Machine Learning Pipeline
# ============================================================

model = Pipeline([

    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            max_features=5000
        )
    ),

    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            random_state=42
        )
    )

])


# ============================================================
# 7. Train Model
# ============================================================

print("\nTraining model...")

model.fit(
    X_train,
    y_train
)

print("Model training completed.")


# ============================================================
# 8. Make Predictions
# ============================================================

print("\nMaking predictions...")

y_pred = model.predict(X_test)


# ============================================================
# 9. Calculate Accuracy
# ============================================================

accuracy = accuracy_score(
    y_test,
    y_pred
)

print("\n" + "=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

print(
    f"\nAccuracy: {accuracy * 100:.2f}%"
)


# ============================================================
# 10. Classification Report
# ============================================================

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred
    )
)


# ============================================================
# 11. Confusion Matrix
# ============================================================

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=["safe", "phishing"]
)

print("\nConfusion Matrix:")
print(cm)


# ============================================================
# 12. Create Model Directory
# ============================================================

os.makedirs(
    MODEL_DIR,
    exist_ok=True
)


# ============================================================
# 13. Save Confusion Matrix
# ============================================================

plt.figure(
    figsize=(7, 5)
)

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Safe", "Phishing"],
    yticklabels=["Safe", "Phishing"]
)

plt.title(
    "Phishing Email Detection - Confusion Matrix"
)

plt.xlabel(
    "Predicted Label"
)

plt.ylabel(
    "Actual Label"
)

plt.tight_layout()

plt.savefig(
    CM_PATH,
    dpi=300
)

plt.close()

print(
    f"\nConfusion matrix saved to: {CM_PATH}"
)


# ============================================================
# 14. Save Trained Model
# ============================================================

joblib.dump(
    model,
    MODEL_PATH
)

print(
    f"Trained model saved to: {MODEL_PATH}"
)


# ============================================================
# 15. Completion Message
# ============================================================

print("\n" + "=" * 60)
print("TRAINING COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nGenerated files:")

print(f"1. {MODEL_PATH}")
print(f"2. {CM_PATH}")

print("\nYou can now use the trained model for prediction.")