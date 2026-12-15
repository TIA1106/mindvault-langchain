
from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt, Command


# 1. Define the shared state
class State(TypedDict):
    action: str
    approved: bool


# 2. Node that asks for human approval
def human_approval(state: State):

    # Pause the graph and wait for human input
    decision = interrupt(
        f"Do you approve this action: {state['action']}?"
    )

    # Store the human's decision
    return {
        "approved": decision
    }


# 3. Node that executes the action
def execute_action(state: State):

    if state["approved"]:
        return {
            "action": "Action approved and executed!"
        }

    return {
        "action": "Action rejected!"
    }


# 4. Initialize the graph builder
builder = StateGraph(State)


# 5. Register the nodes
builder.add_node("human_approval", human_approval)
builder.add_node("execute_action", execute_action)


# 6. Connect the nodes
builder.add_edge(START, "human_approval")
builder.add_edge("human_approval", "execute_action")
builder.add_edge("execute_action", END)


# 7. Create a checkpointer
# It saves the graph state when execution is paused.
checkpointer = MemorySaver()


# 8. Compile the graph with checkpointing
graph = builder.compile(checkpointer=checkpointer)


# 9. Create a conversation/thread configuration
config = {
    "configurable": {
        "thread_id": "approval_1"
    }
}


# 10. Start graph execution
# The graph will pause when it reaches interrupt().
result = graph.invoke(
    {
        "action": "Delete old file",
        "approved": False
    },
    config=config
)

print("GRAPH PAUSED:")
print(result)


# 11. Resume the graph with human approval
# Change True to False to test rejection.
result = graph.invoke(
    Command(resume=True),
    config=config
)

print("\nFINAL RESULT:")
print(result)
