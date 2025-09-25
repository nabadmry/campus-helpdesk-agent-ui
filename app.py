from flask import Flask, render_template, request, jsonify
from agent.core import CampusAgent

app = Flask(__name__)
agent = CampusAgent()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_msg = request.json.get("message")
    response = agent.handle_query(user_msg)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
