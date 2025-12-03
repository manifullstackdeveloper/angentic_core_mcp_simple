from agents.base_agent import BaseAgent

class SmartAgent(BaseAgent):

    def plan(self, task):
        t = task["type"]

        if t == "sentiment":
            return self.call_component("sentiment", "analyze",
                                       {"text": task["text"]})

        if t == "math":
            return self.call_component("math", "add",
                                       {"a": task["a"], "b": task["b"]})

        if t == "weather":
            return self.call_component("weather", "get",
                                       {"city": task["city"]})

        return {"error": "Unknown task"}
