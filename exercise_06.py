
# Exercise 06: RunnableBranch
# Demonstrating conditional execution in LangChain

from langchain_core.runnables import RunnableBranch, RunnableLambda


# Step 1: Create three Python functions for different difficulty levels

def beginner_response(x):
    return "Simple explanation"


def advanced_response(x):
    return "Technical explanation"


def default_response(x):
    return "General explanation"


# Step 2: Convert Python functions into LangChain Runnables

beginner = RunnableLambda(beginner_response)
advanced = RunnableLambda(advanced_response)
default = RunnableLambda(default_response)


# Step 3: Create a RunnableBranch with conditional logic
# It checks conditions in order and executes the first matching Runnable
# If no condition matches, it executes the default Runnable

branch = RunnableBranch(
    (lambda x: x == "beginner", beginner),
    (lambda x: x == "advanced", advanced),
    default
)


# Step 4: Test the branch with different inputs

print("Beginner:", branch.invoke("beginner"))
print("Advanced:", branch.invoke("advanced"))
print("Intermediate:", branch.invoke("intermediate"))
