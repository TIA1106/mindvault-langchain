from langchain_ollama import ChatOllama

def get_chat_model():
    model = ChatOllama(
        model="llama3.2:3b",
        temperature=0.2
    )
    return model