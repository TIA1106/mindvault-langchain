from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
LangChain helps developers build applications powered by Large Language Models.
It provides tools for prompts, models, chains, retrievers, and agents.
Retrieval Augmented Generation allows LLMs to answer questions using external documents.
Vector databases store embeddings and help retrieve relevant information.
"""

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20,
)

chunks = text_splitter.split_text(text)
for x in chunks:
    print(x)