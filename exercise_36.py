# Exercise 36: Agent Conversation History using InMemorySaver but memory disappears once python program closed as stored in ram of device

# Import tool decorator
from langchain_core.tools import tool

# Import local Ollama chat model
from langchain_ollama import ChatOllama

# Import create_agent
from langchain.agents import create_agent

# Import InMemorySaver to save conversation state
from langgraph.checkpoint.memory import InMemorySaver


# STEP 1: Create tools

@tool
def addition(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@tool
def multiplication(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


# STEP 2: Initialize the LLM

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# STEP 3: Put tools into a list

tools = [addition, multiplication]


# STEP 4: Create a checkpointer

memory = InMemorySaver()


# STEP 5: Create an agent with memory

agent = create_agent(
    model=llm,
    tools=[],
    checkpointer=memory,
    system_prompt="You are a helpful conversational assistant. Answer questions using the conversation history. Do not call tools."
)


# STEP 6: Define a conversation ID

# This ID identifies a particular conversation.
# Messages with the same ID share the same conversation history.

config = {
    "configurable": {
        "thread_id": "conversation_1"
    }
}


# STEP 7: Send the first message

response1 = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "My name is Tia."}
        ]
    },
    config=config
)

print("First Response:")
print(response1["messages"][-1].content)


# STEP 8: Send a second message using the SAME thread ID

response2 = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "What is my name?"}
        ]
    },
    config=config
)

print("\nSecond Response:")
print(response2["messages"][-1].content)


# STEP 9: Display conversation history

print("\nComplete Conversation History:")

for message in response2["messages"]:
    print(message.type, ":", message.content)
