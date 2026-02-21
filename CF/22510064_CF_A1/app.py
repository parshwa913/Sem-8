# app.py

from flask import Flask, request, jsonify, render_template
from chatbot import get_response

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_query = data.get("query")

    if not user_query:
        return jsonify({"response": "Please enter a message."})

    response = get_response(user_query)

    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True)