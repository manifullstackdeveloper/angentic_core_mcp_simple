from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/sentiment', methods=['POST'])
def sentiment():
    text = request.json.get('text', '')
    if "good" in text:
        result = "Positive"
    elif "bad" in text:
        result = "Negative"
    else:
        result = "Neutral"
    return jsonify({"sentiment": result})

if __name__ == '__main__':
    app.run(port=5001)
