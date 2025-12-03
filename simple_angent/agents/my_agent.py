import requests

class MyAgent:
    def __init__(self):
        self.sentiment_url = "http://localhost:5001/sentiment"
        self.math_url = "http://localhost:5002/add"

    def analyze_sentiment(self, text):
        response = requests.post(self.sentiment_url, json={"text": text})
        return response.json()["sentiment"]

    def add_numbers(self, a, b):
        response = requests.post(self.math_url, json={"a": a, "b": b})
        return response.json()["result"]

    def plan(self, task: dict):
        """
        Task example: {"type": "sentiment", "text": "I feel good today"}
        """
        if task["type"] == "sentiment":
            return self.analyze_sentiment(task["text"])
        elif task["type"] == "math":
            return self.add_numbers(task["a"], task["b"])
        else:
            return "Unknown task"
