
from flask import Flask, render_template, request
import joblib
import pandas as pd
app = Flask(__name__)
model = joblib.load("best_titanic_pipeline.pkl")
@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None
    if request.method == "POST":
        try:
            passenger = pd.DataFrame([{
                "Pclass": int(request.form["Pclass"]),
                "Sex": request.form["Sex"],
                "Age": float(request.form["Age"]),
                "SibSp": int(request.form["SibSp"]),
                "Parch": int(request.form["Parch"]),
                "Fare": float(request.form["Fare"]),
                "Embarked": request.form["Embarked"]
            }])
            result = model.predict(passenger)[0]
            if result == 1:
                prediction = "Likely Survived"
            else:
                prediction = "Likely Did Not Survive"
        except (ValueError, KeyError):
            error = "Please enter valid passenger details."
    return render_template(
        "index.html",
        prediction=prediction,
        error=error
    )
if __name__ == "__main__":
    app.run(debug=True)
