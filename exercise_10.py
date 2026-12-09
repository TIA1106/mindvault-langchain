from langchain_core.runnables import RunnableLambda,RunnableParallel,RunnablePassthrough

data={"name":"Tia"}

def upper(data):
    return data["name"].upper()

def greeting(data):
    return f"Hello, {data['name']}!"

upper=RunnableLambda(upper)
greeting=RunnableLambda(greeting)

chain=RunnablePassthrough.assign(
    uppercase= upper,
    greeting= greeting
)
result=chain.invoke(data)
print(result)