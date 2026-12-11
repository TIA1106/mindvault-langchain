
# Exercise 34: Complete Tool Calling Cycle
# The LLM requests a tool, Python executes it,
# and the result is sent back to the LLM for a final answer.

# Import the tool decorator
from langchain_core.tools import tool

# Import ChatOllama to use our local LLM
from langchain_ollama import ChatOllama

# Import ToolMessage to send tool results back to the LLM
from langchain_core.messages import ToolMessage


# STEP 1: Create our tools

@tool
def addition(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@tool
def subtraction(a: int, b: int) -> int:
    """Subtract the second number from the first."""
    return a - b


# STEP 2: Initialize the LLM

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# STEP 3: Give the LLM access to our tools

tools = [addition, subtraction]

llm_with_tools = llm.bind_tools(tools)


# STEP 4: Ask the LLM a question

response = llm_with_tools.invoke("What is 20 + 10?")

print("LLM Tool Call:")
print(response.tool_calls)


# STEP 5: Execute the tool requested by the LLM

# Create a dictionary to find tools by their names
tools_by_name = {
    "addition": addition,
    "subtraction": subtraction
}

# Store all tool messages here
tool_messages = []

# Go through every tool requested by the LLM
for tool_call in response.tool_calls:

    # Find which tool the LLM requested
    selected_tool = tools_by_name[tool_call["name"]]

    # Execute that tool using the arguments provided by the LLM
    result = selected_tool.invoke(tool_call["args"])

    print("\nExecuted Tool:", tool_call["name"])
    print("Tool Result:", result)

    # STEP 6: Convert the result into a ToolMessage

    tool_message = ToolMessage(
        content=str(result),
        tool_call_id=tool_call["id"]
    )

    tool_messages.append(tool_message)


# STEP 7: Send the original AI response and tool result back to the LLM

final_response = llm_with_tools.invoke(
    [response] + tool_messages
)

# STEP 8: Print the final natural-language response

print("\nFinal Answer:")
print(final_response.content)
