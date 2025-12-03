from flask import request, jsonify

def analyze():
    text = request.json.get("text", "")
    if "good" in text:
        result = "Positive"
    elif "bad" in text:
        result = "Negative"
    else:
        result = "Neutral"
    return jsonify({"sentiment": result})

def register():
    return "sentiment", {
        "/analyze": analyze
    }
