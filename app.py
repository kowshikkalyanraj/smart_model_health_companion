from flask import Flask, render_template, request, jsonify
from utils.gemini_api import get_gemini_answer
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    try:
        user_input = request.form["question"]
        if not user_input.strip():
            return jsonify({"answer": "Please enter a valid message."})

        # Get Gemini’s response
        response = get_gemini_answer(user_input)

        # If the model returned an error string, handle it
        if response.startswith("Error:"):
            return jsonify({"answer": "Sorry, I encountered an error while processing your request."})
        
        return jsonify({"answer": response})

    except Exception as e:
        print(f"🔥 Flask error: {e}")
        return jsonify({"answer": "Sorry, something went wrong on the server."})

if __name__ == "__main__":
    print("Smart Mental Health Companion running at: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
