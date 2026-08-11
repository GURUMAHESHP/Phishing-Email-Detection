import os
import joblib


# ============================================================
# Configuration
# ============================================================

MODEL_PATH = os.path.join(
    "model",
    "phishing_model.pkl"
)


# ============================================================
# Load Trained Model
# ============================================================

def load_model():

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Trained model not found. "
            "Please run train_model.py first."
        )

    model = joblib.load(MODEL_PATH)

    return model


# ============================================================
# Predict Email
# ============================================================

def predict_email(email_text):

    model = load_model()

    prediction = model.predict(
        [email_text]
    )[0]

    # Get prediction probability if available
    probability = None

    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba(
            [email_text]
        )[0]

        probability = max(probabilities) * 100

    return prediction, probability


# ============================================================
# Main Program
# ============================================================

def main():

    print("=" * 60)
    print("          PHISHING EMAIL DETECTOR")
    print("=" * 60)

    print("\nEnter an email message below.")
    print("Type 'exit' to close the program.")

    while True:

        print("\n" + "-" * 60)

        email_text = input(
            "Enter Email: "
        ).strip()

        if email_text.lower() == "exit":
            print("\nProgram closed.")
            break

        if email_text == "":
            print(
                "\nPlease enter an email message."
            )
            continue

        try:

            prediction, probability = predict_email(
                email_text
            )

            print("\nPrediction:")
            
            if prediction == "phishing":

                print("⚠️ PHISHING EMAIL")

            else:

                print("✅ SAFE EMAIL")

            if probability is not None:

                print(
                    f"Confidence: {probability:.2f}%"
                )

        except Exception as error:

            print(
                f"\nError: {error}"
            )


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    main()