from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    text:str
    word_count:int
    
def clean_text(state: State):
    return {"text": state["text"].strip()}


def uppercase_text(state: State):
    return {"text": state["text"].upper()}


def count_words(state: State):
    return {"word_count": len(state["text"].split())}

# 3. Initialize the graph builder
builder = StateGraph(State)
builder.add_node("clean", clean_text)
builder.add_node("upper", uppercase_text)
builder.add_node("count",count_words)

# 5. Connect nodes with edges
builder.add_edge(START, "clean")
builder.add_edge("clean", "upper")
builder.add_edge("upper", "count")
builder.add_edge("count", END)

# 6. Compile and run
graph = builder.compile()
result = graph.invoke({"text": "hello tia"})
print(result)
print(result["text"])
print(result["word_count"])