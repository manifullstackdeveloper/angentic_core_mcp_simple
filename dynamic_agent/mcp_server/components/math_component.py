from flask import request, jsonify

def add():
    data = request.json
    return jsonify({"result": data["a"] + data["b"]})

def register():
    return "math", {
        "/add": add
    }
