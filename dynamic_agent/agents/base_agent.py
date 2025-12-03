import requests

class BaseAgent:
    MCP_URL = "http://localhost:8000"

    def call_component(self, component, action, payload):
        url = f"{self.MCP_URL}/{component}/{action}"
        response = requests.post(url, json=payload)
        return response.json()
