from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Jarvis is Online 🚀"

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data["question"]

    # simple brain (later we upgrade)
    answer = f"Jarvis received your question: {question}"

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run()
