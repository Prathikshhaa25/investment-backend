from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Backend Running Successfully 🚀"

@app.route("/predict", methods=["POST"])
def risk():
    data = request.json

    portfolio_value = data.get("portfolio_value", 100000)
    volatility = data.get("volatility", 50)

    score = (volatility * 0.6) + (portfolio_value * 0.0001)

    if score > 70:
        level = "High"
    elif score > 40:
        level = "Medium"
    else:
        level = "Low"

    return jsonify({
        "risk_score": round(score, 2),
        "risk_level": level
    })

if __name__ == "__main__":
    app.run(port=5000, debug=True)