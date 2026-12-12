
import os
import tempfile
import hashlib

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader
)

from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_and_split_file(uploaded_file):
    """Load an uploaded file and split it into smaller documents."""

    file_name = uploaded_file.name
    file_extension = os.path.splitext(file_name)[1].lower()

    # Read file bytes and generate a unique content hash.
    file_bytes = uploaded_file.getvalue()
    file_hash = hashlib.sha256(file_bytes).hexdigest()

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=file_extension
        ) as temp_file:
            temp_file.write(file_bytes)
            temp_path = temp_file.name

        # Select the correct loader.
        if file_extension == ".pdf":
            loader = PyPDFLoader(temp_path)

        elif file_extension in [".txt", ".md"]:
            loader = TextLoader(temp_path, encoding="utf-8")

        elif file_extension == ".docx":
            loader = Docx2txtLoader(temp_path)

        else:
            raise ValueError(
                f"Unsupported file type: {file_extension}"
            )

        documents = loader.load()

        # Attach metadata to each document.
        for document in documents:
            document.metadata["source"] = file_name
            document.metadata["file_name"] = file_name
            document.metadata["file_hash"] = file_hash

        # Split documents into chunks.
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=150
        )

        chunks = splitter.split_documents(documents)

        # Give every chunk a stable index.
        for index, chunk in enumerate(chunks):
            chunk.metadata["chunk_index"] = index

        return chunks

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
