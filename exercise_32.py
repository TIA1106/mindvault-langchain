from langchain_core.tools import tool

@tool
def addition(a:int,b:int)->int:
    """add 2 numbers"""
    return a+b

@tool
def subtraction(a:int,b:int)->int:
    """subtract 2 numbers"""
    return a-b

result1 = addition.invoke({"a": 20, "b": 10})
result2 = subtraction.invoke({"a": 20, "b": 10})

print("Addition:", result1)
print("Subtraction:", result2)