from flask import Flask,render_template,request
from model import analyze_email

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict",methods=["POST"])
def predict():

    email = request.form["email"]

    result,score,words,urls = analyze_email(email)

    if result == 1:
        prediction = "Phishing"
    else:
        prediction = "Safe"

    if score > 70:
        risk = "High Risk"
    elif score > 40:
        risk = "Medium Risk"
    else:
        risk = "Low Risk"

    return render_template(
        "index.html",
        prediction=prediction,
        score=score,
        risk=risk,
        words=words,
        urls=urls
    )

if __name__=="__main__":
    app.run(debug=True)