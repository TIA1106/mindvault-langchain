
from typing import TypedDict
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver


# 1. Initialize local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.7
)


# 2. Define State
class State(TypedDict):
    topic: str
    joke: str
    explanation: str


# 3. Define nodes
def prepare_topic(state: State):
    return {
        "topic": state["topic"].strip().lower()
    }


def write_joke(state: State):
    response = llm.invoke(
        f"Write one short, funny joke about {state['topic']}."
    )

    return {
        "joke": response.content
    }


def explain_joke(state: State):
    response = llm.invoke(
        f"Explain this joke briefly:\n{state['joke']}"
    )

    return {
        "explanation": response.content
    }


# 4. Build graph
builder = StateGraph(State)

builder.add_node("prepare_topic", prepare_topic)
builder.add_node("write_joke", write_joke)
builder.add_node("explain_joke", explain_joke)

builder.add_edge(START, "prepare_topic")
builder.add_edge("prepare_topic", "write_joke")
builder.add_edge("write_joke", "explain_joke")
builder.add_edge("explain_joke", END)


# 5. Add checkpointer
memory = MemorySaver()
graph = builder.compile(checkpointer=memory)


# 6. Initial execution
config = {
    "configurable": {
        "thread_id": "pizza_thread"
    }
}

result = graph.invoke(
    {"topic": "pizza", "joke": "", "explanation": ""},
    config
)

print("\n========== ORIGINAL EXECUTION ==========")
print("Topic:", result["topic"])
print("Joke:", result["joke"])
print("Explanation:", result["explanation"])


# 7. Get latest state
latest_state = graph.get_state(config)

print("\n========== LATEST STATE ==========")
print(latest_state.values)


# 8. Inspect checkpoint history
history = list(graph.get_state_history(config))

print("\n========== CHECKPOINT HISTORY ==========")

for snapshot in history:
    print("Values:", snapshot.values)
    print("Next:", snapshot.next)
    print(
        "Checkpoint ID:",
        snapshot.config["configurable"]["checkpoint_id"]
    )
    print("-----------------------------")


# 9. Find checkpoint before write_joke
before_joke = next(
    snapshot
    for snapshot in history
    if snapshot.next == ("write_joke",)
)


# 10. REPLAY from that checkpoint
replay_result = graph.invoke(
    None,
    before_joke.config
)

print("\n========== REPLAY RESULT ==========")
print(replay_result)


# 11. FORK: Change pizza to pasta
fork_config = graph.update_state(
    before_joke.config,
    values={"topic": "pasta"},
    as_node="prepare_topic"
)


# 12. Continue execution from fork
fork_result = graph.invoke(
    None,
    fork_config
)

print("\n========== FORK RESULT ==========")
print("Topic:", fork_result["topic"])
print("Joke:", fork_result["joke"])
print("Explanation:", fork_result["explanation"])


# 13. Inspect original thread history again
print("\n========== ORIGINAL HISTORY ==========")

for snapshot in graph.get_state_history(config):
    print(snapshot.values)


# 14. Inspect forked history
print("\n========== FORKED HISTORY ==========")

for snapshot in graph.get_state_history(fork_config):
    print(snapshot.values)
