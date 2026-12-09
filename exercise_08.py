from langchain_core.runnables import RunnableLambda
def to_uppercase(text):
    return text.upper()

def to_exclaim(text):
    return text+"!"

upper=RunnableLambda(to_uppercase)
exclaim=RunnableLambda(to_exclaim)

chain=upper|exclaim

result=chain.invoke("tia")

print(result)