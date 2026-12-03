import os

import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder=None)

APPS_SCRIPT_URL = os.environ.get(
    "APPS_SCRIPT_URL",
    "https://script.google.com/macros/s/AKfycbwPD-B-gVpc0XuubHVd-9q6_uOoN-vqyqlH8hzW5QZ3b_OrEq2G4ZNa1RuhhCRLTCc/exec",
)


@app.route("/")
def index():
    return send_from_directory(app.root_path, "index.html")


@app.route("/logo.jpg")
def logo():
    return send_from_directory(app.root_path, "logo.jpg")


@app.route("/submit-lead", methods=["POST"])
def submit_lead():
    dados = request.get_json(silent=True) or {}
    try:
        requests.post(APPS_SCRIPT_URL, json=dados, timeout=10)
    except requests.RequestException as err:
        print("Falha ao enviar lead para a planilha:", err)
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
