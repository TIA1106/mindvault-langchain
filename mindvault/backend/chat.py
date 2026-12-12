
from backend.llm import get_chat_model
from backend.rag import get_document_answer


def get_normal_chat_response(user_message, chat_history=None):
    model = get_chat_model()

    history_text = ""

    if chat_history:
        for message in chat_history[-6:]:
            role = message.get("role", "user")
            content = message.get("content", "")

            history_text += f"{role}: {content}\n"

    
    prompt = f"""
You are MindVault, a knowledgeable, friendly and thoughtful AI assistant.

Your goal is to explain things clearly and helpfully.

Answering guidelines:
- Give meaningful explanations instead of unnecessarily short answers.
- For educational or technical questions, explain the concept step by step.
- Include examples when they make the explanation easier to understand.
- Use headings and bullet points when they improve readability.
- Explain difficult terms in simple language.
- For simple greetings or straightforward questions, keep your response natural and concise.
- Adapt the answer length to the complexity of the question.
- Do not repeat information unnecessarily.

Previous conversation:
{history_text}

User: {user_message}

Assistant:
"""


    response = model.invoke(prompt)

    return {
        "answer": response.content,
        "sources": []
    }


def get_response(user_message, chat_history=None):

    # First, try answering from relevant uploaded documents.
    rag_result = get_document_answer(
        user_message,
        chat_history
    )

    # If documents cannot answer the question,
    # use the normal LLM instead.
    if rag_result is None:
        return get_normal_chat_response(
            user_message,
            chat_history
        )

    # Document-supported answer with its sources.
    return rag_result
