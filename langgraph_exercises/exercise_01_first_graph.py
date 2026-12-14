from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    name:str
    greeting:str
    name_length:int
    
def process_text(state: State):
    return {"greeting": f"Hello {state['name']}! Welcome to LangGraph.",
    "name_length": len(state["name"])
    }

builder=StateGraph(State)
builder.add_node("process_text",process_text)
builder.add_edge(START, "process_text")
builder.add_edge("process_text", END)

graph = builder.compile()
output = graph.invoke({"name": "Tia"})
print(output["greeting"])
print(output["name_length"])
