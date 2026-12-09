from langchain_core.runnables import RunnableLambda,RunnableParallel
def to_uppercase(text):
    return text.upper()

def to_exclaim(text):
    return text+"!"

upper=RunnableLambda(to_uppercase)
exclaim=RunnableLambda(to_exclaim)


parallel_chain = RunnableParallel({
    "uppercase": upper,
    "exclamation": exclaim
})

result=parallel_chain.invoke("hello tia")
print(result)