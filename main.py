from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from groq import Groq

app = Flask(__name__)

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    question = request.form.get("question")

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Act like a helpful personal assistant."},
            {"role": "user", "content": question}
        ]
    )

    answer = response.choices[0].message.content.strip()
    return jsonify({"response": answer}), 200

@app.route("/summarize", methods=["POST"])
def summarize():
    email_text = request.form.get("email")

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Act like an expert email assistant."},
            {"role": "user", "content": f"Summarize the following email in 2-3 sentences:\n\n{email_text}"}
        ]
    )

    summary = response.choices[0].message.content.strip()
    return jsonify({"response": summary}), 200

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)