
import re

from langsmith import Client
from langchain_ollama import ChatOllama


# 1. Connect to LangSmith
client = Client()

DATASET_NAME = "LangSmith-Learning-Dataset"


# 2. Load our existing dataset
dataset = client.read_dataset(
    dataset_name=DATASET_NAME
)


# 3. Initialize the local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.2
)


# 4. Define the application being evaluated
def target(inputs: dict) -> dict:

    response = llm.invoke(inputs["question"])

    return {
        "answer": response.content
    }


# 5. Define the LLM judge
def llm_judge_evaluator(
    outputs: dict,
    reference_outputs: dict
) -> dict:

    actual_answer = outputs["answer"]
    expected_answer = reference_outputs["answer"]

    judge_prompt = f"""
    You are an expert evaluator.

    Compare the generated answer with the reference answer.

    Reference answer:
    {expected_answer}

    Generated answer:
    {actual_answer}

    Evaluate the generated answer based on factual correctness
    and meaning, not exact word matching.

    Give a score between 0 and 1:
    0 = Completely incorrect
    0.5 = Partially correct
    1 = Correct

    Respond in exactly this format:

    Score: <number>
    Reason: <short explanation>
    """

    judgment = llm.invoke(judge_prompt).content

    # Extract the score
    match = re.search(
        r"Score:\s*(0(?:\.\d+)?|1(?:\.0+)?)",
        judgment,
        re.IGNORECASE
    )

    if not match:
        raise ValueError(
            f"Could not extract judge score: {judgment}"
        )

    score = float(match.group(1))

    # Extract the judge's explanation
    reason_match = re.search(
        r"Reason:\s*(.*)",
        judgment,
        re.IGNORECASE | re.DOTALL
    )

    reason = reason_match.group(1).strip() if reason_match else judgment

    return {
        "key": "llm_judge",
        "score": score,
        "comment": reason
    }


# 6. Run evaluation
results = client.evaluate(
    target,
    data=DATASET_NAME,
    evaluators=[llm_judge_evaluator],
    experiment_prefix="Local_LLM_Judge"
)


print("\nLLM-AS-A-JUDGE EVALUATION COMPLETED!")
print(results)
