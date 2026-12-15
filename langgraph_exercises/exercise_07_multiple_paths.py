from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    marks: int
    result: str
    
def check_marks(state: State):
    if state["marks"] >= 90:
        return "excellent"
    elif state["marks"] >= 60:
        return "pass"
    else:
        return "fail"
    
def excellent_node(state: State):
    return {"result":"Excellent"}


def pass_node(state: State):
    return {"result":"Pass"}


def fail_node(state: State):
    return {"result":"Fail"}

# 4. Initialize the graph builder
builder = StateGraph(State)


# 5. Register all three nodes
builder.add_node("excellent", excellent_node)
builder.add_node("pass", pass_node)
builder.add_node("fail", fail_node)


# 6. Add conditional routing directly from START
builder.add_conditional_edges(
    START,
    check_marks,
    {
        "excellent": "excellent",
        "pass": "pass",
        "fail": "fail"
    }
)


# 7. Connect every possible path to END
builder.add_edge("excellent", END)
builder.add_edge("pass", END)
builder.add_edge("fail", END)


# 8. Compile the graph
graph = builder.compile()


# 9. Run the graph
result = graph.invoke({
    "marks": 35,
    "result": ""
})

print(result)