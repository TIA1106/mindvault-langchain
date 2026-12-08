
# Exercise 03: RunnableLambda, RunnableSequence and RunnableParallel

from langchain_core.runnables import RunnableLambda, RunnableParallel


# Step 1: Create two normal Python functions
def to_uppercase(text):
    return text.upper()


def add_exclamation(text):
    return text + "!"


# Step 2: Convert Python functions into LangChain Runnables
uppercase_runnable = RunnableLambda(to_uppercase)
add_exclamation_runnable = RunnableLambda(add_exclamation)


# Step 3: Create a sequential chain
# First adds an exclamation mark, then converts text to uppercase
chain = add_exclamation_runnable | uppercase_runnable

result = chain.invoke("hello langchain")

print("Sequential Output:")
print(result)


# Step 4: Create a parallel chain
# Both Runnables receive the same original input
parallel_chain = RunnableParallel({
    "uppercase": uppercase_runnable,
    "exclamation": add_exclamation_runnable
})

parallel_result = parallel_chain.invoke("hello langchain")

print("\nParallel Output:")
print(parallel_result)
