from backend.llm import get_chat_model

model = get_chat_model()

response = model.invoke("Introduce yourself as MindVault.")

print(response.content)