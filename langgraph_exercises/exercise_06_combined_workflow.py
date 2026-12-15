from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    count:int
    status:str
    
def increment_counter(state: State):
    return {"count":state["count"]+1}

def check_counter(state: State):
    if state["count"]<5:
        return "continue"
    else:
        return "complete"
    
def mark_complete(state:State):
    return {"status":"Completed"}

builder=StateGraph(State)
builder.add_node("increment",increment_counter)
builder.add_node("mark_complete",mark_complete)

builder.add_edge(START,"increment")

builder.add_conditional_edges(
    "increment",
    check_counter,
    {
        "continue":"increment",
        "complete":"mark_complete"
    }
)

builder.add_edge("mark_complete", END)


# 10. Compile the graph
graph = builder.compile()


# 11. Run the graph
result = graph.invoke({
    "count": 0,
    "status": ""
})


# 12. Display final State
print(result)