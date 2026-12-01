from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "AI Monitoring Service is running"
    })

@app.route("/api/monitoring/status", methods=["GET"])
def monitoring_status():
    return jsonify({
        "camera_status": "Ready",
        "ai_status": "Running"
    })

if __name__ == "__main__":
    app.run(port=8000, debug=True)