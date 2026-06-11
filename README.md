# RAG_v2

A modular Retrieval-Augmented Generation (RAG) prototype for document-based question answering using LangChain, Chroma, HuggingFace BGE embeddings, and Google Gemini.

## Project Overview

This repository implements a simple RAG pipeline for ingesting documents, building a vector database, rewriting conversational queries, retrieving relevant passages, and generating grounded answers.

Key features:
- Document ingestion from `txt`, `csv`, `pdf`, and `docx`
- Chunking with overlap to preserve context in retrieval
- Embedding generation using `BAAI/bge-small-en-v1.5`
- Persistent Chroma vector store
- Conversational query rewriting with Gemini
- Answer generation using Gemini with document grounding

## Repository Structure

- `src/chat.py` - interactive console application for question answering
- `src/ingest.py` - document ingestion pipeline and vector store creation
- `src/generation/generator.py` - prompt construction and content generation using Google Gemini
- `src/memory/query_rewriter.py` - rewrite follow-up questions to standalone queries
- `src/retireval/load_vector.py` - load the persistent Chroma database and create a retriever
- `src/retireval/retriever.py` - retrieve relevant chunks for a query
- `src/ingestion/document_loader.py` - file loader for the supported document formats
- `src/ingestion/chunker.py` - chunking logic for long documents
- `src/ingestion/vector_store.py` - create and persist the Chroma vector store
- `doc/` - sample documents used for ingestion and testing

## Prerequisites

- Python 3.11+ (project contains a `ragv2` virtual environment and dependencies)
- Google GenAI access for Gemini model usage
- Optional: local GPU support for embeddings if you adjust `model_kwargs`

## Installation

1. Clone the repository or open the workspace.
2. Activate the virtual environment if available:

```powershell
& .\ragv2\Scripts\Activate.ps1
```

3. Install dependencies if not already installed:

```powershell
pip install -r requirements.txt
```

4. Create a `.env` file in the repository root to store your Google GenAI credentials. Example:

```env
GOOGLE_API_KEY=your_api_key_here
```

> The exact environment variable names may vary depending on your Google GenAI client setup.

## Usage

### 1. Build the document vectors

Run the ingestion script to load documents, split them into chunks, and store embeddings in Chroma:

```powershell
python src\ingest.py
```

This will process files in the `doc/` folder and persist the vector database to `src/vector/db/chroma_db`.

### 2. Start the chat interface

Use the chat script to ask questions against the built vector store:

```powershell
python src\chat.py
```

Enter a query at the prompt. Type `quit` to exit.

## How It Works

1. `src/ingest.py` loads supported documents from `doc/`.
2. `src/ingestion/chunker.py` splits long text into overlapping chunks.
3. `src/ingestion/vector_store.py` builds a Chroma persistence layer with BGE embeddings.
4. `src/retireval/load_vector.py` loads the vector database and exposes a retriever.
5. `src/memory/query_rewriter.py` rewrites conversational queries into standalone questions.
6. `src/generation/generator.py` combines the rewritten query, retrieved documents, and conversation history into a Gemini prompt for answer generation.

## Configuration

- `CHROMA_PERSIST_DIR` - optional environment variable to customize Chroma persistence directory.
- `GOOGLE_API_KEY` / GenAI credentials - required for `google.genai` client usage.

## Notes

- The project is built for CPU inference by default (`model_kwargs={'device': 'cpu'}`) and may be slower on large document sets.
- The generator instructs the model to answer only using retrieved documents and to decline when information is unavailable.
- The retriever defaults to returning the top 3 relevant chunks.

## Troubleshooting

- If ingestion fails, verify the document types and encodings in `doc/`.
- If the Gemini client fails, confirm your API key and environment variable setup.
- If there are no retrieved documents, ensure the vector store was created successfully and the correct persistence directory is used.

## License

This repository does not include an explicit license file. Add a `LICENSE` file if you want to define reuse permissions.
