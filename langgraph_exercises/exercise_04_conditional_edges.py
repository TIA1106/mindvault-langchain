
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define the State
class State(TypedDict):
    text: str
    category: str
    
# 2. Routing function: decides which path to follow
def check_length(state: State):
    word_count = len(state["text"].split())

    if word_count > 5:
        return "long"
    else:
        return "short"


# 3. Node for long text
def long_text(state: State):
    return {"category": "Long text"}


# 4. Node for short text
def short_text(state: State):
    return {"category": "Short text"}


# 5. Initialize the graph builder
builder = StateGraph(State)

# 6. Add nodes
builder.add_node("long_text", long_text)
builder.add_node("short_text", short_text)

# 7. Add conditional edges
builder.add_conditional_edges(
    START,
    check_length,
    {
        "long": "long_text",
        "short": "short_text"
    }
)

# 8. Connect both nodes to END
builder.add_edge("long_text", END)
builder.add_edge("short_text", END)

# 9. Compile the graph
graph = builder.compile()


# 10. Run the graph
result = graph.invoke({
    "text": "I love learning LangGraph every day",
    "category": ""
})

print(result)