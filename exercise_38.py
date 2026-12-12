from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langgraph.checkpoint.sqlite import SqliteSaver

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

config_1={
    "configurable":{
        "thread_id":"exercise38_chat_1"
    }
}

config_2={
    "configurable":{
        "thread_id":"exercise38_chat_2"
    }
}

with SqliteSaver.from_conn_string("mindvault_memory.db") as memory:
    agent = create_agent(
    model=llm,
    tools=[],
    checkpointer=memory,
    system_prompt="You are a helpful assistant. Remember each conversation separately."
    )
    response1=agent.invoke(
        {
            "messages":[
                {"role":"user", "content": "My favourite project is MindVault."}
            ]
        },
        config=config_1
    )
    
    print("Chat 1:", response1["messages"][-1].content)
    
    response2 = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "I am learning Python."}
        ]
    },
    config=config_2
)

    print("Chat 2:", response2["messages"][-1].content)
    test1 = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "What is my favourite project?"}
        ]
    },
    config=config_1
)

    print("\nChat 1 memory:", test1["messages"][-1].content)
    
    test2 = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "What language am I learning?"}
        ]
    },
    config=config_2
)

    print("\nChat 2 memory:", test2["messages"][-1].content)