
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition


# 1. Create a calculator tool
# @tool converts this Python function into an AI-callable tool.

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers and return the result."""

    return a * b


# 2. Put all our tools into a list
tools = [multiply]


# 3. Initialize the Ollama model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 4. Connect the tools to the AI model
# The model can now decide when it needs to call multiply().
llm_with_tools = llm.bind_tools(tools)


# 5. Create the chatbot node
def chatbot(state: MessagesState):

    # Send the conversation to the AI model.
    # The model may respond normally or request a tool.
    response = llm_with_tools.invoke(state["messages"])

    # Return the AI response to the graph state.
    return {
        "messages": [response]
    }


# 6. Initialize the graph builder
builder = StateGraph(MessagesState)


# 7. Register the nodes
builder.add_node("chatbot", chatbot)

# ToolNode automatically executes whichever tool the AI requested.
builder.add_node("tools", ToolNode(tools))


# 8. Connect the graph
builder.add_edge(START, "chatbot")

# Check whether the AI requested a tool.
# If yes, go to tools.
# If not, finish the graph.
builder.add_conditional_edges(
    "chatbot",
    tools_condition
)

# After executing a tool, send its result back to the chatbot.
builder.add_edge("tools", "chatbot")


# 9. Compile the graph
graph = builder.compile()


# 10. Invoke the graph with a user question
result = graph.invoke(
    {
        "messages": [
            HumanMessage(
                content="What is 25 multiplied by 4?"
            )
        ]
    }
)


# 11. Display the conversation
print("\nCONVERSATION:")

for message in result["messages"]:
    print(f"\n{message.type}: {message.content}")

    # Display tool calls if the AI requested any.
    if message.tool_calls:
        print("Tool calls:", message.tool_calls)
