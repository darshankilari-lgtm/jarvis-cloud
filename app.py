from flask import Flask, request, jsonify, send_from_directory
import datetime
import wikipedia

app = Flask(__name__, static_folder="static")

# Serve website
@app.route("/")
def index():
    return send_from_directory("static", "index.html")

# AI endpoint
@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question","")

    answer = brain(question)

    return jsonify({"answer": answer})


def brain(q):
    q = q.lower()

    if "time" in q:
        return datetime.datetime.now().strftime("The time is %I:%M %p")

    if "date" in q:
        return datetime.datetime.now().strftime("Today's date is %B %d, %Y")

    if "who are you" in q:
        return "I am Jarvis, your intelligent assistant created by Darshan."

    try:
        return wikipedia.summary(q, sentences=2)
    except:
        return "I couldn't find a clear answer, but I am learning every day."


if __name__ == "__main__":
    app.run()
