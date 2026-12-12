from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langchain.agents import create_agent

@tool
def addition(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@tool
def multiplication(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

# Initialize our local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Put both tools into a list
tools = [addition, multiplication]

# Give the LLM access to these tools
llm_with_tools = llm.bind_tools(tools)

# Create an agent with our LLM and tools
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a helpful calculator assistant. Use the available tools to perform calculations accurately."
)

result = agent.invoke({
    "messages": [
        {"role": "user", "content": "What is 20 + 10? Then multiply the answer by 5."}
    ]
})

# Print every message generated during agent execution
for message in result["messages"]:

    print("\nMessage Type:", message.type)
    print("Content:", message.content)

    # Check whether this message contains tool calls
    tool_calls = getattr(message, "tool_calls", [])

    if tool_calls:
        print("Tool Calls:", tool_calls)