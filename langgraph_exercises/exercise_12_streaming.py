
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define the shared state
class State(TypedDict):
    text: str
    word_count: int


# 2. Define the nodes
def clean_text(state: State):
    cleaned = state["text"].strip()
    return {"text": cleaned}


def uppercase_text(state: State):
    upper = state["text"].upper()
    return {"text": upper}


def count_words(state: State):
    count = len(state["text"].split())
    return {"word_count": count}


# 3. Initialize the graph
builder = StateGraph(State)

# YOUR TURN BELOW
builder.add_node("clean_text",clean_text)
builder.add_node("uppercase_text",uppercase_text)
builder.add_node("count_words",count_words)

builder.add_edge(START,"clean_text")
builder.add_edge("clean_text","uppercase_text")
builder.add_edge("uppercase_text","count_words")

graph=builder.compile()

# Run the graph using streaming
# stream() yields an update whenever a node completes.
for chunk in graph.stream(
    {"text": "   hello langgraph world   ", "word_count": 0}
):
    print(chunk)