
from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama


# 1. Define the graph state
class State(TypedDict):
    topic: str
    explanation: str
    revision: str


# 2. Initialize the LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.2
)


# 3. Define graph nodes
def explain_topic(state: State):
    response = llm.invoke(
        f"Explain {state['topic']} in two simple sentences."
    )

    return {"explanation": response.content}


def make_revision(state: State):
    response = llm.invoke(
        f"Convert this explanation into 3 short revision points: "
        f"{state['explanation']}"
    )

    return {"revision": response.content}


# 4. Build the graph
builder = StateGraph(State)

builder.add_node("explain_topic", explain_topic)
builder.add_node("make_revision", make_revision)

builder.add_edge(START, "explain_topic")
builder.add_edge("explain_topic", "make_revision")
builder.add_edge("make_revision", END)

graph = builder.compile()


# 5. Run the graph
result = graph.invoke(
    {"topic": "LangGraph"},
    config={"run_name": "LangGraph_LangSmith_Trace"}
)

print("\nFINAL REVISION NOTES:\n")
print(result["revision"])
