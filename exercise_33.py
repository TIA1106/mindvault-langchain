from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)
from langchain_core.tools import tool

@tool
def addition(a:int,b:int)->int:
    """add 2 numbers"""
    return a+b

@tool
def subtraction(a:int,b:int)->int:
    """subtract 2 numbers"""
    return a-b

tools = [addition, subtraction]

llm_with_tools=llm.bind_tools(tools)
response = llm_with_tools.invoke("What is 20 + 10?")

print(response)

for tool_call in response.tool_calls:
    selected_tool = {
        "addition": addition,
        "subtraction": subtraction
    }[tool_call["name"]]

    result = selected_tool.invoke(tool_call["args"])

    print("Tool:", tool_call["name"])
    print("Result:", result)
    