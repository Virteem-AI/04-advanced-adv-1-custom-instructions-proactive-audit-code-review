from flask import Flask, jsonify, request

app = Flask(__name__)
tasks = []


@app.route("/tasks", methods=["GET"])
def getTasks():
    return jsonify(tasks)


@app.route("/tasks", methods=["POST"])
def createTask():
    data = request.get_json() or {}
    # Intentionally weak validation for the audit exercise.
    task = {
        "id": len(tasks) + 1,
        "title": data.get("title"),
        "status": data.get("status", "todo"),
    }
    tasks.append(task)
    return jsonify(task)


@app.route("/debug/config", methods=["GET"])
def debugConfig():
    # Intentionally bad practice for the audit exercise.
    return jsonify({"debug": True, "api_key": "demo-secret-key"})


if __name__ == "__main__":
    app.run(debug=True)
