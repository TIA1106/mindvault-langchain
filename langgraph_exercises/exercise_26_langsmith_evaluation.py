
from langsmith import Client
from langchain_ollama import ChatOllama


# 1. Connect to LangSmith
client = Client()

DATASET_NAME = "LangSmith-Learning-Dataset"


# 2. Load the existing dataset
dataset = client.read_dataset(
    dataset_name=DATASET_NAME
)


# 3. Initialize the local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.2
)


# 4. Define the application we want to evaluate
def target(inputs: dict) -> dict:

    response = llm.invoke(inputs["question"])

    return {
        "answer": response.content
    }


# 5. Define a custom evaluator
def keyword_evaluator(
    outputs: dict,
    reference_outputs: dict
) -> dict:

    actual = outputs["answer"].lower()
    expected = reference_outputs["answer"].lower()

    keywords = expected.split()

    matched = sum(
        1 for word in keywords if word in actual
    )

    score = matched / len(keywords)

    return {
        "key": "keyword_match",
        "score": score
    }


# 6. Run evaluation
results = client.evaluate(
    target,
    data=DATASET_NAME,
    evaluators=[keyword_evaluator],
    experiment_prefix="Local_Ollama_Evaluation"
)


print("\nEVALUATION COMPLETED!")
print(results)
