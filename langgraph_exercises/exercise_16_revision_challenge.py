from typing_extensions import TypedDict
from langgraph.graph import START,END,StateGraph

class State(TypedDict):
    marks: int
    result: str
    
def decision(state: State):
    if state["marks"]>=60:
        return "pass"
    else:
        return "fail"
    
def pass_node(state: State):
    return {"result":"pass"}
def fail_node(state: State):
    return {"result":"fail"}

builder=StateGraph(State)

builder.add_node("pass_node",pass_node)
builder.add_node("fail_node",fail_node)

builder.add_conditional_edges(
    START,
    decision,{
        "pass":"pass_node",
        "fail":"fail_node"
    }
)

builder.add_edge("pass_node",END)
builder.add_edge("fail_node",END)

graph = builder.compile()

result = graph.invoke({
    "marks": 95,
    "result": ""
})

print(result)
