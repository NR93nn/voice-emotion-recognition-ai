from flask import Flask, render_template, jsonify
from predict import predict_emotion

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict")
def predict():
    emotion = predict_emotion()
    return jsonify({"emotion": emotion})

if __name__ == "__main__":
    app.run(debug=True)