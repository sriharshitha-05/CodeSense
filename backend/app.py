from execution_service import execute_code
from flask import Flask, request, jsonify
from flask_cors import CORS
from detector import detect_code
from activity_tracker import start_session, stop_session, get_activity

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to CodeSense API",
        "status": "Running"
    })

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        data = request.get_json()

        if not data or not data.get("code"):
            return jsonify({"error": "No code provided"}), 400

        code = data["code"]
        filename = data.get("filename")

        result = detect_code(code, filename)

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/run", methods=["POST"])
def run_code():
    try:
        data = request.get_json(silent=True) or {}

        code = data.get("code", "")
        language = data.get("language", "Python")
        user_input = data.get("input", "")

        if not isinstance(code, str) or not code.strip():
            return jsonify({"error": "Please enter some code."}), 400

        if len(code) > 20000 or len(user_input) > 5000:
            return jsonify({"error": "Input is too large."}), 400

        result = execute_code(code, language, user_input)
        return jsonify(result)

    except Exception:
        app.logger.exception("Code execution failed")
        return jsonify({
            "error": "Unable to execute code. Please try again."
        }), 500

@app.route("/start-session", methods=["POST"])
def start_tracking():
    data = request.get_json()
    language = data.get("language", "Unknown")
    return jsonify(start_session(language))


@app.route("/stop-session", methods=["POST"])
def stop_tracking():
    return jsonify(stop_session())


@app.route("/activity", methods=["GET"])
def activity():
    return jsonify(get_activity())

if __name__ == "__main__":
    app.run(debug=True, port=5000)