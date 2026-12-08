
# Import ChatPromptTemplate to create a structured prompt
from langchain_core.prompts import ChatPromptTemplate

# Create a prompt with system and user messages
# {topic} and {level} are variables that will be supplied later
prompt = ChatPromptTemplate([
    ("system", "You are a helpful learning assistant."),
    ("user", "Explain the topic {topic} at {level} difficulty."),
])

# Import ChatOllama to connect LangChain with our local Ollama model
from langchain_ollama import ChatOllama

# Import StrOutputParser to convert the model's response into a plain string
from langchain_core.output_parsers import StrOutputParser

# Create an output parser
parser = StrOutputParser()

# Initialize the local Llama 3.2 model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0,  # Makes responses more consistent and less random
)

# Connect the prompt, model, and parser using LCEL (pipe operator)
chain = prompt | llm | parser

# Execute the complete chain by providing values for prompt variables
result = chain.invoke({
    "topic": "Deep learning",
    "level": "Intermediate"
})

# Display the final response
print(result)
