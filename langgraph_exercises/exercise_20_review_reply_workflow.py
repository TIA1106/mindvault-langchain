
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 1. Define State
class State(TypedDict):
    sentiment: str
    result: str

# 2. Define nodes
def positive(state: State):
    return {"result": "This is a positive review!"}

def negative(state: State):
    return {"result": "This is a negative review!"}

# 3. Define routing function
def check_sentiment(state: State):
    if state["sentiment"] == "positive":
        return "positive"
    else:
        return "negative"

# 4. Build graph
builder = StateGraph(State)

builder.add_node("positive", positive)
builder.add_node("negative", negative)

builder.add_conditional_edges(
    START,
    check_sentiment,
    {
        "positive": "positive",
        "negative": "negative"
    }
)

builder.add_edge("positive", END)
builder.add_edge("negative", END)

# 5. Compile
graph = builder.compile()

# 6. Test
result = graph.invoke({"sentiment": "negative", "result": ""})
print(result)
