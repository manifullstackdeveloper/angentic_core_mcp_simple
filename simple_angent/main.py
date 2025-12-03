from agents.my_agent import MyAgent

myagent = MyAgent()

# Task 1: Sentiment analysis
task1 = {"type": "sentiment", "text": "I am feeling good today!"}
print("Sentiment Result:", myagent.plan(task1))

# Task 2: Math addition
task2 = {"type": "math", "a": 5, "b": 7}
print("Math Result:", myagent.plan(task2))