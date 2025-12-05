from flask import Flask, request, jsonify
from flask_cors import CORS
from orchestrator import Orchestrator

app = Flask(__name__)
CORS(app)
orch = Orchestrator()

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    user_msg = data.get("message", "")
    response = orch.handle_user_message(user_msg)
    return jsonify(response)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
