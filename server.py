
from flask import Flask, render_template, request, jsonify

from ai_engine import (
    explain_code,
    detect_bugs,
    optimize_code,
    generate_code
)

app = Flask(__name__)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Code Explanation
@app.route("/api/explain", methods=["POST"])
def explain():
    data = request.get_json(silent=True) or {}

    code = data.get("code", "").strip()
    language = data.get("language", "Python")

    if not code:
        return jsonify({"error": "Please enter code."}), 400

    result = explain_code(code, language)
    return jsonify({"result": result})


# Bug Detection
@app.route("/api/debug", methods=["POST"])
def debug():
    data = request.get_json(silent=True) or {}

    code = data.get("code", "").strip()
    language = data.get("language", "Python")

    if not code:
        return jsonify({"error": "Please enter code."}), 400

    result = detect_bugs(code, language)
    return jsonify({"result": result})


# Code Optimization
@app.route("/api/optimize", methods=["POST"])
def optimize():
    data = request.get_json(silent=True) or {}

    code = data.get("code", "").strip()
    language = data.get("language", "Python")

    if not code:
        return jsonify({"error": "Please enter code."}), 400

    result = optimize_code(code, language)
    return jsonify({"result": result})


# Code Generation
@app.route("/api/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}

    requirement = data.get("requirement", "").strip()
    language = data.get("language", "Python")

    if not requirement:
        return jsonify({"error": "Please describe your requirement."}), 400

    result = generate_code(requirement, language)
    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
