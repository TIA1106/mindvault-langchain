
from typing_extensions import TypedDict
from typing import Annotated
import operator

from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama


# 1. Initialize our local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 2. Define the shared state
class State(TypedDict):
    essay: str

    # Collect evaluations from parallel nodes
    evaluations: Annotated[list, operator.add]

    final_feedback: str


# 3. Define three independent evaluation nodes

def evaluate_clarity(state: State):
    response = llm.invoke(
        f"""
        Evaluate the clarity of this UPSC essay.

        Check whether the ideas are clear,
        understandable and logically expressed.

        Essay:
        {state['essay']}

        Give concise feedback.
        """
    )

    return {
        "evaluations": [
            f"CLARITY:\n{response.content}"
        ]
    }


def evaluate_analysis(state: State):
    response = llm.invoke(
        f"""
        Evaluate the depth of analysis of this UPSC essay.

        Check the quality of arguments,
        examples, reasoning and critical thinking.

        Essay:
        {state['essay']}

        Give concise feedback.
        """
    )

    return {
        "evaluations": [
            f"DEPTH OF ANALYSIS:\n{response.content}"
        ]
    }


def evaluate_language(state: State):
    response = llm.invoke(
        f"""
        Evaluate the language quality of this UPSC essay.

        Check grammar, vocabulary, sentence structure
        and writing style.

        Essay:
        {state['essay']}

        Give concise feedback.
        """
    )

    return {
        "evaluations": [
            f"LANGUAGE:\n{response.content}"
        ]
    }


# 4. Combine all evaluations
def generate_final_feedback(state: State):

    combined_evaluations = "\n\n".join(
        state["evaluations"]
    )

    response = llm.invoke(
        f"""
        You are a UPSC essay evaluator.

        Combine these three independent evaluations
        into one final assessment.

        Include:
        1. Overall strengths
        2. Areas of improvement
        3. Practical suggestions

        Evaluations:
        {combined_evaluations}
        """
    )

    return {
        "final_feedback": response.content
    }


# 5. Build the graph
builder = StateGraph(State)


# Register nodes
builder.add_node("evaluate_clarity", evaluate_clarity)
builder.add_node("evaluate_analysis", evaluate_analysis)
builder.add_node("evaluate_language", evaluate_language)
builder.add_node("generate_final_feedback", generate_final_feedback)


# 6. Create parallel branches
builder.add_edge(START, "evaluate_clarity")
builder.add_edge(START, "evaluate_analysis")
builder.add_edge(START, "evaluate_language")


# 7. Wait for all three evaluations
builder.add_edge("evaluate_clarity", "generate_final_feedback")
builder.add_edge("evaluate_analysis", "generate_final_feedback")
builder.add_edge("evaluate_language", "generate_final_feedback")


# 8. Final node connects to END
builder.add_edge("generate_final_feedback", END)


# 9. Compile the graph
graph = builder.compile()


# 10. Test with a sample essay
essay = """
Education is one of the most important pillars
of national development. It helps individuals
develop knowledge, critical thinking and skills.

However, access to quality education remains
unequal in many parts of India. Rural areas often
face shortages of trained teachers and resources.

The government must improve infrastructure,
teacher training and digital accessibility to
make education inclusive and equitable.
"""

# for input from terminal - essay = input("Enter your UPSC essay:\n")

result = graph.invoke({
    "essay": essay,
    "evaluations": [],
    "final_feedback": ""
})


# 11. Display results
print("\n========== INDIVIDUAL EVALUATIONS ==========\n")

for evaluation in result["evaluations"]:
    print(evaluation)
    print("-" * 60)


print("\n========== FINAL FEEDBACK ==========\n")
print(result["final_feedback"])
