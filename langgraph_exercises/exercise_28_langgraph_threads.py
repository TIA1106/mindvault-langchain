
from typing import TypedDict

from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import MemorySaver


# 1. Create the local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.2
)



def chatbot(state: MessagesState):

    history_text = ""

    # All messages except the latest user message
    for message in state["messages"][:-1]:
        role = "assistant" if message.type == "ai" else "user"
        history_text += f"{role}: {message.content}\n"

    # Latest user message
    user_message = state["messages"][-1].content

    prompt = f"""
You are MindVault, a knowledgeable, friendly and thoughtful AI assistant.

Your goal is to explain things clearly and helpfully.

Answering guidelines:
- Read and use the previous conversation.
- Remember information the user has shared earlier.
- Answer follow-up questions using conversation history.
- Never claim the conversation has just started if previous messages exist.

Previous conversation:
{history_text}

User: {user_message}

Assistant:
"""

    response = llm.invoke(prompt)

    return {
        "messages": [response]
    }



# 3. Build the graph
builder = StateGraph(MessagesState)

builder.add_node("chatbot", chatbot)

builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)


# 4. Add checkpointing
memory = MemorySaver()

graph = builder.compile(checkpointer=memory)


# 5. Use one conversation ID
THREAD_ID = "tia_langsmith_conversation_01"

config = {
    "configurable": {
        "thread_id": THREAD_ID
    },
    "metadata": {
        "thread_id": THREAD_ID
    }
}


# 6. First message
response1 = graph.invoke(
    {
        "messages": [
            HumanMessage(content="My favourite project is MindVault.")
        ]
    },
    config=config
)

print("FIRST RESPONSE:")
print(response1["messages"][-1].content)


# 7. Second message, same thread
response2 = graph.invoke(
    {
        "messages": [
            HumanMessage(content="Do you remember my favourite project?")
        ]
    },
    config=config
)

print("\nSECOND RESPONSE:")
print(response2["messages"][-1].content)


# 8. Inspect saved conversation state
saved_state = graph.get_state(config)

print("\nSAVED CONVERSATION:")
for message in saved_state.values["messages"]:
    print(message.type, ":", message.content)