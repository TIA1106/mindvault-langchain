from typing import TypedDict
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

class LinkedInState(TypedDict):
    topic: str
    post: str
    feedback: str
    score: int
    iteration: int
    
def generate_post(state: LinkedInState):

    prompt = f"""
    Write an engaging LinkedIn post about:
    {state['topic']}

    Requirements:
    - Start with an interesting hook.
    - Use simple, engaging language.
    - Include useful insights.
    - End with a question to encourage engagement.
    """

    response = llm.invoke(prompt)

    return {
        "post": response.content,
        "iteration": 1
    }
    
def evaluate_post(state: LinkedInState):

    prompt = f"""
    Evaluate this LinkedIn post on a scale of 1 to 10.

    Post:
    {state['post']}

    Give:
    1. A quality score from 1 to 10.
    2. Specific feedback for improvement.

    Return your response in exactly this format:

    SCORE: 8
    FEEDBACK: The hook is good, but the conclusion needs improvement.
    """

    response = llm.invoke(prompt).content.strip()

    score_line = next(
        line for line in response.splitlines()
        if line.strip().startswith("SCORE:")
    )

    feedback_line = next(
        line for line in response.splitlines()
        if line.strip().startswith("FEEDBACK:")
    )

    score = int(score_line.split(":", 1)[1].strip())
    feedback = feedback_line.split(":", 1)[1].strip()

    return {
        "score": score,
        "feedback": feedback
    }
    
def optimize_post(state: LinkedInState):

    prompt = f"""
    Improve this LinkedIn post using the feedback below.

    Original post:
    {state['post']}

    Feedback:
    {state['feedback']}

    Write the improved post only.
    """

    response = llm.invoke(prompt)

    return {
        "post": response.content,
        "iteration": state["iteration"] + 1
    }
    
def should_continue(state: LinkedInState):

    if state["score"] >= 10:
        return "end"

    return "improve"

builder = StateGraph(LinkedInState)

# Add nodes
builder.add_node("generate_post", generate_post)
builder.add_node("evaluate_post", evaluate_post)
builder.add_node("optimize_post", optimize_post)

# Fixed edges
builder.add_edge(START, "generate_post")
builder.add_edge("generate_post", "evaluate_post")

# Conditional edge
builder.add_conditional_edges(
    "evaluate_post",
    should_continue,
    {
        "improve": "optimize_post",
        "end": END
    }
)

# Loop back to evaluator
builder.add_edge("optimize_post", "evaluate_post")

# Compile
graph = builder.compile()

result = graph.invoke({
    "topic": "Importance of AI in education",
    "post": "",
    "feedback": "",
    "score": 0,
    "iteration": 0
})

print("\n========== FINAL LINKEDIN POST ==========")
print(result["post"])

print("\n========== ITERATIONS ==========")
print(result["iteration"])