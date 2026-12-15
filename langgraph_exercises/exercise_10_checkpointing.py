
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage, AIMessage


# 1. Define the chatbot node
def chatbot(state: MessagesState):

    # Get the latest user message
    user_message = state["messages"][-1].content

    # Generate a response
    response = f"You said: {user_message}"

    return {
        "messages": [AIMessage(content=response)]
    }


# 2. Initialize the graph builder
builder = StateGraph(MessagesState)

builder.add_node("chatbot",chatbot)

builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

checkpointer = MemorySaver()
graph = builder.compile(checkpointer=checkpointer)

config = {
    "configurable": {
        "thread_id": "conversation_1"
    }
}

result = graph.invoke(
    {
        "messages": [
            HumanMessage(content="Hi! My name is Tia.")
        ]
    },
    config=config
)

print(result)
result2 = graph.invoke(
    {
        "messages": [
            HumanMessage(content="What is my name?")
        ]
    },
    config=config
)

print(result2)