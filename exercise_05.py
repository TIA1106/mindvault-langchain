
# Exercise 05: RunnablePassthrough.assign()
# Demonstrating how to preserve original data and add a new field.

from langchain_core.runnables import RunnablePassthrough, RunnableLambda

# Step 1: Create the input dictionary
data = {
    "name": "Tia",
    "course": "Computer Science"
}

# Step 2: Define a function that converts the name into uppercase
def upper(data):
    return data["name"].upper()

# Step 3: Convert the Python function into a LangChain Runnable
upper_runnable = RunnableLambda(upper)

# Step 4: Use assign() to add a new field to the original dictionary
# The original fields remain unchanged.
# The new field 'uppercase_name' stores the result of upper_runnable.
chain = RunnablePassthrough.assign(
    uppercase_name=upper_runnable
)

# Step 5: Execute the chain with the input dictionary
result = chain.invoke(data)

# Step 6: Print the updated dictionary
print(result)
