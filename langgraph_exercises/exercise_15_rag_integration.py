from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    question: str
    context: str
    answer: str
    
def retrieval(state: State):
    return {"context":"Paxos is a consensus protocol."}

def generate_answer(state: State):
    return {
        "answer": f"According to the context: {state['context']}"
    }
    
builder = StateGraph(State)

builder.add_node("retrieval", retrieval)
builder.add_node("generate_answer", generate_answer)

builder.add_edge(START, "retrieval")
builder.add_edge("retrieval", "generate_answer")
builder.add_edge("generate_answer", END)

graph = builder.compile()

result = graph.invoke({
    "question": "What is Paxos?",
    "context": "",
    "answer": ""
})

print(result)