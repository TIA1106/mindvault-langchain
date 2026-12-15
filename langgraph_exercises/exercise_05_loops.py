from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    count:int
    
def increment_counter(state:State):
    return {"count":state["count"]+1}

def check_counter(state:State):
    if state["count"]<3:
        return "continue"
    else:
        return "stop"
    
builder = StateGraph(State)

builder.add_node("increment", increment_counter)

builder.add_edge(START, "increment")

builder.add_conditional_edges(
    "increment",
    check_counter,
    {
        "continue": "increment",
        "stop": END
    }
)

graph = builder.compile()

result = graph.invoke({"count": 0})

print(result)