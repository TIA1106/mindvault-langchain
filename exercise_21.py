
# Exercise 21: Building a Basic RAG Pipeline
# RAG = Retrieval Augmented Generation

# Import Chroma vector store
from langchain_chroma import Chroma

# Import local embedding and chat models from Ollama
from langchain_ollama import OllamaEmbeddings, ChatOllama

# Import prompt template and output parser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Import RunnablePassthrough
from langchain_core.runnables import RunnablePassthrough


# STEP 1: Initialize the embedding model
# Converts text into numerical vectors for similarity search.
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


# STEP 2: Load the existing Chroma database
# Connects to the database created in earlier exercises.
vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)


# STEP 3: Create a retriever
# Retrieves the 2 most relevant documents for a query.
retriever = vector_store.as_retriever(
    search_kwargs={"k": 2}
)


# STEP 4: Initialize the local LLM
# ChatOllama uses our locally running Llama model.
# temperature=0 makes responses more consistent.
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# STEP 5: Create the prompt template
# {context} will contain retrieved documents.
# {question} will contain the user's question.
prompt = ChatPromptTemplate.from_template(
    """
    Answer the question using ONLY the following context.

    If the answer is not present in the context,
    say that you don't know.

    Context:
    {context}

    Question:
    {question}
    """
)


# STEP 6: Format retrieved documents
# Extracts page_content from each Document.
# Joins multiple documents into one string.
def format_docs(docs):
    return "\n\n".join(
        doc.page_content for doc in docs
    )


# STEP 7: Build the RAG chain using LCEL
rag_chain = (
    {
        # Retrieve documents and convert them into context.
        "context": retriever | format_docs,

        # Pass the original question forward unchanged.
        "question": RunnablePassthrough()
    }
    # Insert context and question into the prompt.
    | prompt

    # Send the formatted prompt to the LLM.
    | llm

    # Convert the model response into plain text.
    | StrOutputParser()
)


# STEP 8: Ask a question
question = "How do computers learn from data?"


# STEP 9: Execute the RAG chain
response = rag_chain.invoke(question)


# STEP 10: Display the question and answer
print("Question:", question)
print("Answer:", response)
