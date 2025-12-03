from flask import request, jsonify

def get_weather():
    city = request.json.get("city", "")
    return jsonify({"weather": f"Sunny in {city} (mocked)"})

def register():
    return "weather", {
        "/get": get_weather
    }
