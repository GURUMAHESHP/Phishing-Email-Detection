import os
import joblib
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image


# ============================================================
# CONFIGURATION
# ============================================================

MODEL_PATH = os.path.join(
    "model",
    "phishing_model.pkl"
)

CONFUSION_MATRIX_PATH = os.path.join(
    "model",
    "confusion_matrix.png"
)


# ============================================================
# LOAD MODEL
# ============================================================

try:
    model = joblib.load(MODEL_PATH)
except FileNotFoundError:
    model = None


# ============================================================
# APPEARANCE
# ============================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ============================================================
# MAIN WINDOW
# ============================================================

app = ctk.CTk()

app.title("Phishing Email Detection System")

app.geometry("950x700")

app.resizable(False, False)


# ============================================================
# TITLE
# ============================================================

title = ctk.CTkLabel(
    app,
    text="🛡 Phishing Email Detection System",
    font=("Arial", 30, "bold")
)

title.pack(pady=(25, 5))


subtitle = ctk.CTkLabel(
    app,
    text="Machine Learning Based Email Security Analysis",
    font=("Arial", 15)
)

subtitle.pack(pady=(0, 20))


# ============================================================
# EMAIL INPUT FRAME
# ============================================================

input_frame = ctk.CTkFrame(
    app,
    corner_radius=12
)

input_frame.pack(
    fill="x",
    padx=30,
    pady=10
)


input_label = ctk.CTkLabel(
    input_frame,
    text="Enter Email Content",
    font=("Arial", 18, "bold")
)

input_label.pack(
    anchor="w",
    padx=20,
    pady=(15, 8)
)


email_box = ctk.CTkTextbox(
    input_frame,
    width=850,
    height=180,
    font=("Arial", 15),
    corner_radius=8
)

email_box.pack(
    padx=20,
    pady=(0, 20)
)


# ============================================================
# BUTTON FRAME
# ============================================================

button_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

button_frame.pack(
    pady=15
)


# ============================================================
# ANALYZE FUNCTION
# ============================================================

def analyze_email():

    if model is None:

        messagebox.showerror(
            "Model Not Found",
            "The trained model was not found.\n\n"
            "Please run train_model.py first."
        )

        return


    email_text = email_box.get(
        "1.0",
        "end"
    ).strip()


    if email_text == "":

        messagebox.showwarning(
            "Input Required",
            "Please enter an email message."
        )

        return


    try:

        # Make prediction
        prediction = model.predict(
            [email_text]
        )[0]


        # Calculate confidence
        confidence = None

        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(
                [email_text]
            )[0]

            confidence = max(
                probabilities
            ) * 100


        # ====================================================
        # PHISHING RESULT
        # ====================================================

        if prediction == "phishing":

            result_label.configure(
                text="⚠ PHISHING EMAIL",
                text_color="#ff4d4d"
            )

            explanation_label.configure(
                text=(
                    "This email contains patterns "
                    "associated with phishing messages."
                )
            )


        # ====================================================
        # SAFE RESULT
        # ====================================================

        else:

            result_label.configure(
                text="✓ SAFE EMAIL",
                text_color="#00d26a"
            )

            explanation_label.configure(
                text=(
                    "No strong phishing pattern was detected "
                    "by the trained model."
                )
            )


        # ====================================================
        # CONFIDENCE
        # ====================================================

        if confidence is not None:

            confidence_label.configure(
                text=f"Prediction Confidence: {confidence:.2f}%"
            )

        else:

            confidence_label.configure(
                text="Prediction Confidence: Not Available"
            )


        status_label.configure(
            text="Status: Analysis Completed"
        )


    except Exception as error:

        messagebox.showerror(
            "Prediction Error",
            str(error)
        )


# ============================================================
# CLEAR FUNCTION
# ============================================================

def clear_email():

    email_box.delete(
        "1.0",
        "end"
    )

    result_label.configure(
        text="Waiting for Analysis",
        text_color="white"
    )

    explanation_label.configure(
        text="Enter an email message and click Analyze Email."
    )

    confidence_label.configure(
        text="Prediction Confidence: --"
    )

    status_label.configure(
        text="Status: Ready"
    )


# ============================================================
# SHOW CONFUSION MATRIX
# ============================================================

def show_confusion_matrix():

    if not os.path.exists(
        CONFUSION_MATRIX_PATH
    ):

        messagebox.showerror(
            "File Not Found",
            "Confusion matrix image was not found.\n\n"
            "Please run train_model.py first."
        )

        return


    matrix_window = ctk.CTkToplevel(
        app
    )

    matrix_window.title(
        "Confusion Matrix"
    )

    matrix_window.geometry(
        "650x600"
    )

    matrix_window.resizable(
        False,
        False
    )


    matrix_title = ctk.CTkLabel(
        matrix_window,
        text="Model Confusion Matrix",
        font=("Arial", 22, "bold")
    )

    matrix_title.pack(
        pady=20
    )


    try:

        image = Image.open(
            CONFUSION_MATRIX_PATH
        )

        image.thumbnail(
            (550, 450)
        )

        matrix_image = ctk.CTkImage(
            light_image=image,
            dark_image=image,
            size=image.size
        )

        image_label = ctk.CTkLabel(
            matrix_window,
            text="",
            image=matrix_image
        )

        image_label.pack(
            pady=10
        )

    except Exception as error:

        messagebox.showerror(
            "Image Error",
            str(error)
        )


# ============================================================
# BUTTONS
# ============================================================

analyze_button = ctk.CTkButton(
    button_frame,
    text="🔍 Analyze Email",
    width=200,
    height=45,
    font=("Arial", 15, "bold"),
    command=analyze_email
)

analyze_button.pack(
    side="left",
    padx=10
)


clear_button = ctk.CTkButton(
    button_frame,
    text="🧹 Clear",
    width=140,
    height=45,
    font=("Arial", 15),
    command=clear_email
)

clear_button.pack(
    side="left",
    padx=10
)


matrix_button = ctk.CTkButton(
    button_frame,
    text="📊 Confusion Matrix",
    width=190,
    height=45,
    font=("Arial", 15),
    command=show_confusion_matrix
)

matrix_button.pack(
    side="left",
    padx=10
)


# ============================================================
# RESULT FRAME
# ============================================================

result_frame = ctk.CTkFrame(
    app,
    corner_radius=12
)

result_frame.pack(
    fill="x",
    padx=30,
    pady=10
)


result_title = ctk.CTkLabel(
    result_frame,
    text="Analysis Result",
    font=("Arial", 18, "bold")
)

result_title.pack(
    pady=(15, 5)
)


result_label = ctk.CTkLabel(
    result_frame,
    text="Waiting for Analysis",
    font=("Arial", 25, "bold"),
    text_color="white"
)

result_label.pack(
    pady=5
)


confidence_label = ctk.CTkLabel(
    result_frame,
    text="Prediction Confidence: --",
    font=("Arial", 16)
)

confidence_label.pack(
    pady=5
)


explanation_label = ctk.CTkLabel(
    result_frame,
    text="Enter an email message and click Analyze Email.",
    font=("Arial", 14)
)

explanation_label.pack(
    pady=(5, 15)
)


# ============================================================
# STATUS
# ============================================================

status_label = ctk.CTkLabel(
    app,
    text="Status: Ready",
    font=("Arial", 15)
)

status_label.pack(
    pady=10
)


# ============================================================
# FOOTER
# ============================================================

footer = ctk.CTkLabel(
    app,
    text="Developed by Guru Mahesh | AIML Internship Project",
    font=("Arial", 12)
)

footer.pack(
    pady=(0, 10)
)


# ============================================================
# START APPLICATION
# ============================================================

app.mainloop()