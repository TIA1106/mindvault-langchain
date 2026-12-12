from backend.chat import get_response

# Simulate an earlier conversation
history = [
    {
        "role": "user",
        "content": "My favourite project is MindVault."
    },
    {
        "role": "assistant",
        "content": "That's great! Tell me more about it."
    }
]

# Ask a follow-up question
response = get_response(
    "What is my favourite project?",
    history
)

print("MindVault:", response)