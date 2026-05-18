from flask import Flask, jsonify
from flask_cors import CORS
from model import run_ml

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Backend is Running ✅"

@app.route('/predict')
def predict():
    result = run_ml()
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)