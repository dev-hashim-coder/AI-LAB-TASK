#py -3.12 app.py  to run this code in terminal
import pandas as pd
import joblib
from flask import Flask, render_template, request
app = Flask(__name__)
model = joblib.load("modeltraining.pkl")
@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None
    if request.method == "POST":
        try:
            user_score = request.form.get("user_score", "").strip()
            ratings_count = request.form.get("ratings_count", "").strip()
            if user_score == "" or ratings_count == "":
                raise ValueError("Please enter both values.")
            user_score = float(user_score)
            ratings_count = float(ratings_count)
            if user_score < 0 or user_score > 10:
                raise ValueError("User Score must be between 0 and 10.")
            if ratings_count < 0:
                raise ValueError("Ratings Count cannot be negative.")
            input_data = pd.DataFrame(
                [[user_score, ratings_count]],
                columns=["User Score", "User Ratings Count"]
            )
            prediction = model.predict(input_data)[0]
        except ValueError as e:
            error = str(e)
        except Exception:
            error = "Something went wrong. Please check your input."
    return render_template(
        "index.html",
        prediction=prediction,
        error=error
    )
if __name__ == "__main__":
    app.run(debug=True)