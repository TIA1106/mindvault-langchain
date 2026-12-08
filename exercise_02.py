
# Import BaseModel to define a Pydantic schema
from pydantic import BaseModel

# Import ChatOllama to connect LangChain with our local Ollama model
from langchain_ollama import ChatOllama

# Import ChatPromptTemplate to create structured prompts
from langchain_core.prompts import ChatPromptTemplate


# Create a prompt template with system and user messages
# {topic} and {difficulty} are variables that will be supplied later
prompt = ChatPromptTemplate([
    ("system", """You are a helpful learning assistant.
    Explain the given topic in simple language appropriate to the requested difficulty level.
    Provide exactly three important key points.
    Include one practical, real-world example that demonstrates how the topic is used.
    Make sure the example is an actual application, not just another definition."""),
    ("user", "Explain the topic {topic} at {difficulty} difficulty."),
])


# Initialize the local Llama 3.2 chat model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0,  # Makes responses more consistent and less random
)


# Define a Pydantic model to specify the expected response structure
class LearningResponse(BaseModel):
    topic: str                 # Topic being explained
    difficulty: str            # Difficulty level of the explanation
    key_points: list[str]      # List containing important points as strings
    example: str               # Practical example related to the topic


# Configure the chat model to return responses following our Pydantic schema
structured_llm = llm.with_structured_output(LearningResponse)


# Connect the prompt template and structured-output model using LCEL
chain = prompt | structured_llm


# Execute the chain by passing values for the prompt variables
result = chain.invoke({
    "topic": "machine learning",
    "difficulty": "beginner"
})


# Display the structured Pydantic response
print(result)

# Convert the Pydantic object into a regular Python dictionary
print(result.model_dump())
