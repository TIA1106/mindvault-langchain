from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    name:str
    greeting:str
    greeting_length:int
    
def greet_node(state: State):
    return {"greeting": f"Hello, {state['name']}!"}

def format_node(state: State):
    return {"greeting_length": len(state["greeting"])}

# 3. Initialize the graph builder
builder = StateGraph(State)
builder.add_node("greeter", greet_node)
builder.add_node("formatter", format_node)

# 5. Connect nodes with edges
builder.add_edge(START, "greeter")
builder.add_edge("greeter", "formatter")
builder.add_edge("formatter", END)

# 6. Compile and run
graph = builder.compile()
result = graph.invoke({"name": "Alex"})
print(result)
print(result["greeting"])
print(result["greeting_length"])