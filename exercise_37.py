
# Exercise 37: Persistent Agent Memory using SQLite

# Import the local LLM
from langchain_ollama import ChatOllama

# Import LangChain agent creation function
from langchain.agents import create_agent

# Import SQLite checkpointer
from langgraph.checkpoint.sqlite import SqliteSaver


# STEP 1: Initialize the local LLM

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# STEP 2: Create SQLite database connection

# This creates a database file if it doesn't already exist.
# Conversation checkpoints will be stored in this file.

with SqliteSaver.from_conn_string("mindvault_memory.db") as memory:

    # STEP 3: Create agent with persistent memory

    agent = create_agent(
        model=llm,
        tools=[],
        checkpointer=memory,
        system_prompt="You are a helpful assistant. Remember the conversation history and answer questions using it."
    )

    # STEP 4: Define conversation ID

    config = {
        "configurable": {
            "thread_id": "conversation_1"
        }
    }

    # STEP 5: Send first message

    response1 = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": "My favourite project is MindVault."}
            ]
        },
        config=config
    )

    print("First Response:")
    print(response1["messages"][-1].content)

    # STEP 6: Send second message

    response2 = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": "What is my favourite project?"}
            ]
        },
        config=config
    )

    print("\nSecond Response:")
    print(response2["messages"][-1].content)

# The SQLite connection closes here.
# The database file and saved checkpoints remain on disk.
