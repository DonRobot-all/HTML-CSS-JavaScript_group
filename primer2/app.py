from flask import Flask, jsonify, request
from flask import send_from_directory

app = Flask(__name__)
scores = [{"name": "Аня", "crystals": 12}]

@app.get("/")
def index():
    return send_from_directory(".", "index.html")

@app.get("/api/scores")
def get_scores():
    return jsonify(scores)

@app.post("/api/scores")
def add_score():
    data = request.get_json()
    name = str(data.get("name", "")).strip()
    crystals = data.get("crystals")
    if not name or not isinstance(crystals, int):
        error = {"ok": False, "error": "Ошибка"}
        return jsonify(error), 400
    item = {"name": name, "crystals": crystals}
    scores.append(item)
    scores.sort(key=lambda s: s["crystals"],
                reverse=True)
    return jsonify({"ok": True}), 201

if __name__ == "__main__":
    app.run(debug=True)
