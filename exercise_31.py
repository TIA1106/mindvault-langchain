from langchain_core.tools import tool

@tool
def multiply(a:int, b:int)->int:
    """multiply 2 numbers"""
    return a*b

print(multiply.name)
print(multiply.description)
print(multiply.args)

result = multiply.invoke({"a": 10, "b": 5})

print("Result:", result)