
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama


# 1. Create the prompt template
prompt = ChatPromptTemplate.from_template(
    "You are a helpful AI tutor. Explain {topic} in simple words."
)

# 2. Create our local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.2
)

# 3. Create a chain
chain = prompt | llm | StrOutputParser()

# 4. Invoke the chain
response = chain.invoke(
    {"topic": "What is LangGraph?"},
    config={"run_name": "First_LangSmith_Trace"}
)

print("\nLLM RESPONSE:\n")
print(response)
