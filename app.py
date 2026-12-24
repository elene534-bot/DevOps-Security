from flask import Flask, jsonify

app = Flask(__name__)

REMINDERS = [
    {"course": "Algorithms", "type": "exam", "due": "2026-12-22", "title": "Final Exam"},
    {"course": "DevOps", "type": "assignment", "due": "2026-12-20", "title": "Security Report"},
]


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/reminders")
def reminders():
    return jsonify(REMINDERS)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000) 
# 0.0.0.0 ip changed to 127.0.0.1
