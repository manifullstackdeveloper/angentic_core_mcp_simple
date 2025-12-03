from agents.smart_agent import SmartAgent

agent = SmartAgent()

print("Sentiment →", agent.plan({"type": "sentiment", "text": "I feel good"}))
print("Math →", agent.plan({"type": "math", "a": 10, "b": 20}))
print("Weather →", agent.plan({"type": "weather", "city": "Bangalore"}))