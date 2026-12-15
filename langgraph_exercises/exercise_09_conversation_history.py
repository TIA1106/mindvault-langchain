
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langchain_core.messages import HumanMessage, AIMessage


# 1. Define the chatbot node
def chatbot(state: MessagesState):

    # Get the complete conversation history
    messages = state["messages"]

    # Get the latest message
    latest_message = messages[-1].content

    # Count how many messages are in the history
    message_count = len(messages)

    # Generate a response
    response = (
        f"You said: {latest_message}. "
        f"I can see {message_count} messages in this conversation."
    )

    return {
        "messages": [AIMessage(content=response)]
    }

builder=StateGraph(MessagesState)

builder.add_node("chatbot",chatbot)

builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

graph=builder.compile()

result = graph.invoke({
    "messages": [
    HumanMessage(content="Hi!"),
    AIMessage(content="Hello! How can I help?"),
    HumanMessage(content="What did I just say?")
]
})

print(result)
