
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langchain_core.messages import HumanMessage, AIMessage


# 1. Define a node that responds to the user
def chatbot(state: MessagesState):

    # Get the latest user message
    user_message = state["messages"][-1].content

    # Create a response
    response = f"You said: {user_message}"

    # Return the AI response as a message
    return {
        "messages": [AIMessage(content=response)]
    }

builder=StateGraph(MessagesState)

builder.add_node("chatbot",chatbot)

builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

graph=builder.compile()

result = graph.invoke({
    "messages": [HumanMessage(content="Hello LangGraph!")]
})

print(result)