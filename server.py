from flask import Flask, jsonify, request, abort
from pathlib import Path
from activity_agent import ActivityAgent
import pandas as pd

app = Flask(__name__)
agent = ActivityAgent(log_path="logs/Activity_Log.csv")

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Activity Monitoring Agent is running.",
        "endpoints": {
            "/predict": "POST JSON sensor readings to get activity prediction.",
            "/run_sample": "GET to run sample input from test.csv if available.",
            "/history": "GET to read recent activity log entries."
        },
        "example": {
            "sensor": {"feature_1": 0.1, "feature_2": 0.2}
        }
    })

@app.route("/predict", methods=["POST"])
def predict():
    if not request.is_json:
        abort(400, description="Request body must be JSON.")

    sensor_data = request.get_json()
    if not isinstance(sensor_data, dict):
        abort(400, description="JSON body must be a sensor dictionary.")

    try:
        result = agent.analyze(sensor_data)
        return jsonify(result)
    except Exception as exc:
        abort(500, description=str(exc))

@app.route("/run_sample", methods=["GET"])
def run_sample():
    sample_file = Path("test.csv")
    if not sample_file.exists():
        abort(404, description="Sample file test.csv not found.")

    try:
        df = pd.read_csv(sample_file)
        reports = agent.analyze_batch(df)
        return jsonify({
            "message": "Sample run completed.",
            "count": len(reports),
            "reports": reports[:5]
        })
    except Exception as exc:
        abort(500, description=str(exc))

@app.route("/history", methods=["GET"])
def history():
    log_path = Path(agent.logger.file_path)
    if not log_path.exists():
        abort(404, description="Activity log file not found.")

    try:
        df = pd.read_csv(log_path)
        return jsonify({
            "log_count": len(df),
            "recent": df.tail(10).to_dict(orient="records")
        })
    except Exception as exc:
        abort(500, description=str(exc))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
