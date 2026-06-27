#from flask import Flask, request
#import joblib
#import pandas as pd

#app = Flask(__name__)

# Load model
#model = joblib.load("medical_insurance_model.pkl")

#@app.route("/")
#def home():
    #return "Medical Insurance Cost Prediction API"

#@app.route("/predict", methods=["POST"])
#def predict():

    #data = request.json

    #df = pd.DataFrame([data])

    #prediction = model.predict(df)

    #return {
        #"Predicted Cost": float(prediction[0])
    #}

#if __name__ == "__main__":
    #app.run(debug=True)

from flask import Flask, request, render_template
import joblib
import pandas as pd

app = Flask(__name__)

# Load model
model = joblib.load("medical_insurance_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    age = int(request.form["age"])
    sex = int(request.form["sex"])
    bmi = float(request.form["bmi"])
    children = int(request.form["children"])
    smoker = int(request.form["smoker"])
    region = int(request.form["region"])

    data = pd.DataFrame([{
        "age": age,
        "sex": sex,
        "bmi": bmi,
        "children": children,
        "smoker": smoker,
        "region": region
    }])

    prediction = model.predict(data)

    return render_template(
        "index.html",
        prediction_text=f"Predicted Insurance Cost: ₹{prediction[0]:,.2f}"
    )

if __name__ == "__main__":
    app.run(debug=True)