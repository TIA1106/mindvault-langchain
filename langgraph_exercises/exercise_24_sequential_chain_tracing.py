
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_ollama import ChatOllama


# Create the local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.2
)

# First LLM operation: explain a topic
prompt1 = ChatPromptTemplate.from_template(
    "Explain {topic} in 2 simple sentences."
)

chain1 = prompt1 | llm | StrOutputParser()


# Second LLM operation: create revision notes
prompt2 = ChatPromptTemplate.from_template(
    "Convert this explanation into 3 short revision points:\n{explanation}"
)

chain2 = prompt2 | llm | StrOutputParser()


# Connect both operations sequentially
chain = (
    chain1
    | RunnableLambda(
        lambda explanation: {"explanation": explanation}
    )
    | chain2
)


# Execute the complete chain
response = chain.invoke(
    {"topic": "LangGraph"},
    config={"run_name": "Sequential_Chain_Trace"}
)

print("\nFINAL REVISION NOTES:\n")
print(response)
