
# Exercise 04: RunnablePassthrough, RunnableLambda and RunnableParallel

# Import the required LangChain Runnables
from langchain_core.runnables import (
    RunnablePassthrough,
    RunnableParallel,
    RunnableLambda
)


# Step 1: Create a custom Python function
# This function converts the input text into uppercase
def uppercase_runnable(text):
    return text.upper()


# Step 2: Create a RunnablePassthrough
# It passes the original input without modifying it
passthrough = RunnablePassthrough()


# Step 3: Wrap the custom Python function using RunnableLambda
# We pass the function itself, not its result
upper = RunnableLambda(uppercase_runnable)


# Step 4: Create a parallel chain
# Both branches receive the same original input
parallel = RunnableParallel({
    "original": passthrough,
    "uppercase": upper
})


# Step 5: Execute the parallel chain using invoke()
result = parallel.invoke("hello langchain")


# Step 6: Display the combined results
print(result)
