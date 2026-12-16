
import operator
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define the shared state
class State(TypedDict):
    # operator.add combines lists from parallel nodes
    results: Annotated[list, operator.add]


# 2. Define the parallel nodes

def node_a(state: State):
    return {
        "results": ["Strike rate: 150"]
    }


def node_b(state: State):
    return {
        "results": ["Boundary runs: 42"]
    }


# 3. Create the graph builder
builder = StateGraph(State)


# 4. Register nodes
builder.add_node("node_a", node_a)
builder.add_node("node_b", node_b)


# 5. Connect both nodes to START
builder.add_edge(START, "node_a")
builder.add_edge(START, "node_b")


# 6. Connect both nodes to END
builder.add_edge("node_a", END)
builder.add_edge("node_b", END)


# 7. Compile the graph
graph = builder.compile()


# 8. Execute the graph
result = graph.invoke({
    "results": []
})


# 9. Display the final state
print(result)
