
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage, AIMessage


# 1. Define the chatbot node
def chatbot(state: MessagesState):

    user_message = state["messages"][-1].content

    # Count all messages in this conversation
    message_count = len(state["messages"])

    response = (
        f"You said: {user_message}. "
        f"Total messages: {message_count}"
    )

    return {
        "messages": [AIMessage(content=response)]
    }


# 2. Initialize the graph
builder = StateGraph(MessagesState)

builder.add_node("chatbot",chatbot)

builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

checkpointer = MemorySaver()
graph = builder.compile(checkpointer=checkpointer)

config_user1 = {
    "configurable": {
        "thread_id": "user_1"
    }
}

config_user2 = {
    "configurable": {
        "thread_id": "user_2"
    }
}



# 1. First conversation: User 1
result1 = graph.invoke(
    {
        "messages": [
            HumanMessage(content="My name is Tia.")
        ]
    },
    config=config_user1
)

print(result1["messages"][-1].content)


# 2. Second conversation: User 2
result2 = graph.invoke(
    {
        "messages": [
            HumanMessage(content="My name is Alex.")
        ]
    },
    config=config_user2
)

print(result2["messages"][-1].content)


# 3. Continue User 1's conversation
result3 = graph.invoke(
    {
        "messages": [
            HumanMessage(content="How are you?")
        ]
    },
    config=config_user1
)

print(result3["messages"][-1].content)
