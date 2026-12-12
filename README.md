# MindVault 🧠

**Your personal AI-powered knowledge assistant.**

MindVault is a locally running AI knowledge assistant that lets you upload documents, ask questions about their contents, and interact with an AI assistant through a conversational interface.

This repository documents my journey of learning LangChain through hands-on exercises and applying those concepts to build a practical AI-powered application.

## 📚 Learning Journey: LangChain Exercises

Before building MindVault, I worked through a collection of hands-on Python exercises to understand the fundamentals of building applications with LangChain.

The exercises cover concepts such as:

- **LLM Integration:** Connecting local language models using Ollama.
- **Prompt Engineering:** Creating and structuring prompts.
- **Output Parsing:** Working with structured and parsed model responses.
- **LCEL and Runnables:** Understanding chains, parallel execution and branching.
- **Document Processing:** Loading documents and splitting text into chunks.
- **Embeddings:** Converting text into numerical vector representations.
- **Vector Databases:** Storing and retrieving information using ChromaDB.
- **Retrieval:** Similarity search, retrievers and Maximal Marginal Relevance (MMR).
- **RAG:** Building document-grounded question-answering systems.
- **Conversation Memory:** Exploring how conversational context can be maintained.

These exercises helped establish the concepts and practical skills used in the development of MindVault.

## ✨ About MindVault

MindVault is the practical application developed using the concepts explored in the exercises.

### Features

- **Document Q&A:** Ask questions about uploaded documents using Retrieval-Augmented Generation (RAG).
- **Multiple file formats:** Upload PDF, TXT, Markdown and DOCX documents.
- **Source references:** View document names and page references.
- **Persistent chat history:** Save, revisit and delete conversations.
- **Local AI:** Run language models locally through Ollama.
- **Semantic search:** Retrieve relevant document chunks using vector embeddings.
- **Document library:** Keep uploaded documents available across conversations.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| LangChain | LLM and RAG orchestration |
| Ollama | Local language model runtime |
| Llama 3.2 (3B) | Chat and response generation |
| Nomic Embed Text | Text embeddings |
| ChromaDB | Vector database |
| SQLite | Persistent chat history |

## 📋 Prerequisites

Before running MindVault, install:

1. Python 3.10 or newer.
2. [Ollama](https://ollama.com/download).
3. Git.

## 🚀 Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd mindvault-langchain
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the Ollama models

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Make sure Ollama is running.

### 5. Run MindVault

```bash
streamlit run mindvault/app.py
```

## 🧠 How MindVault Works

MindVault uses Retrieval-Augmented Generation (RAG):

1. A user uploads a document.
2. The document is loaded and split into smaller chunks.
3. Text chunks are converted into embeddings using Nomic Embed Text.
4. ChromaDB stores the embeddings.
5. A user asks a question.
6. Relevant document chunks are retrieved.
7. The retrieved context is passed to Llama 3.2 through LangChain and Ollama.
8. The generated response is displayed with available source references.

When document context is insufficient, MindVault can fall back to its general conversational assistant.

## 📁 Project Structure

```text
mindvault-langchain/
│
├── exercise_*.py          # LangChain learning exercises
│
├── mindvault/
│   ├── app.py
│   └── backend/
│       ├── chat.py
│       ├── database.py
│       ├── document.py
│       ├── llm.py
│       ├── rag.py
│       └── vectorstore.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 💾 Local Data Storage

MindVault stores data locally:

- SQLite stores chat history.
- ChromaDB stores document embeddings.

These databases are generated on the user's computer and are not included in the repository.

## 🧪 Application Tests

The project includes basic test scripts:

```bash
python mindvault/test_llm.py
python mindvault/test_chat.py
python mindvault/test_chat_history.py
```

## 🔮 Future Improvements

- Improved document management and deletion.
- Support for additional document formats.
- More robust RAG evaluation.
- Improved retrieval and answer relevance.
- Optional cloud-based model support.

## 📌 Note

MindVault currently uses locally hosted Ollama models. Users need to install Ollama and download the required models separately.

---

**Built with curiosity, experimentation, and a love for learning.** 💗