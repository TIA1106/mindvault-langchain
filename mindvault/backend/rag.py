
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from backend.llm import get_chat_model
from backend.vectorstore import get_vector_store


# Starting relevance threshold. We can tune this using real tests.
RELEVANCE_THRESHOLD = 0.35

RAG_PROMPT = ChatPromptTemplate.from_template("""
You are MindVault, a document-grounded AI assistant.

Your task is to answer the user's question using the DOCUMENT CONTEXT.

Important rules:
- Use the document context as the factual source for your answer.
- Conversation history is only for understanding follow-up questions.
- Do not use general knowledge to fill gaps in the documents.
- Do not invent facts or citations.
- If the context does not contain enough information to answer,
  output exactly: NOT_IN_CONTEXT
- Do not explain the marker or add anything else when using it.

Conversation history:
{history}

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Answer:
""")


def format_history(chat_history):
    if not chat_history:
        return ""

    history_text = ""

    for message in chat_history[-6:]:
        role = message.get("role", "user")
        content = message.get("content", "")

        history_text += f"{role}: {content}\n"

    return history_text


def get_document_answer(question, chat_history=None):
    vector_store = get_vector_store()

    # No documents have been uploaded.
    if vector_store._collection.count() == 0:
        return None

    # Retrieve documents with relevance scores.
    results = vector_store.similarity_search_with_relevance_scores(
        question,
        k=3
    )

    # Keep only documents relevant to the question.
    relevant_docs = [
        (document, score)
        for document, score in results
        if score >= RELEVANCE_THRESHOLD
    ]

    # No sufficiently relevant documents: use normal LLM.
    if not relevant_docs:
        return None

    documents = [document for document, score in relevant_docs]

    context = "\n\n".join(
        document.page_content for document in documents
    )

    model = get_chat_model()

    chain = RAG_PROMPT | model | StrOutputParser()

    answer = chain.invoke({
        "history": format_history(chat_history),
        "context": context,
        "question": question
    }).strip()

    # The model found that the context could not answer the question.
    if answer == "NOT_IN_CONTEXT":
        return None

    # Only now do we attach document sources.
    sources = []
    seen_sources = set()

    for document in documents:
        metadata = document.metadata

        file_name = metadata.get(
            "file_name",
            metadata.get("source", "Unknown file")
        )

        page = metadata.get("page")

        # Convert zero-based PDF page to human-readable page number.
        if page is not None:
            page = int(page) + 1

        source_key = (file_name, page)

        if source_key not in seen_sources:
            seen_sources.add(source_key)

            sources.append({
                "file": file_name,
                "page": page
            })

    return {
        "answer": answer,
        "sources": sources
    }
