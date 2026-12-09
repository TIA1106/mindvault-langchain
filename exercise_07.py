
# Exercise 07: Combining RunnableLambda and RunnablePassthrough.assign()
# Demonstrating how to add multiple computed fields to an input dictionary.

from langchain_core.runnables import RunnablePassthrough, RunnableLambda

# Step 1: Define a function to convert the topic into uppercase
def uppercase(data):
    return data["topic"].upper()

# Step 2: Define a function to calculate the topic length
def topic_length(data):
    return len(data["topic"])

# Step 3: Wrap both Python functions as LangChain Runnables
uppercase_runnable = RunnableLambda(uppercase)
length_runnable = RunnableLambda(topic_length)

# Step 4: Create a chain that preserves the original input
# and adds two new fields using the Runnables
chain = RunnablePassthrough.assign(
    uppercase_topic=uppercase_runnable,
    topic_length=length_runnable
)

# Step 5: Create the input dictionary
data = {
    "topic": "machine learning"
}

# Step 6: Execute the chain
result = chain.invoke(data)

# Step 7: Display the output
print(result)
