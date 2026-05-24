# Receptionist Agent

A FastAPI-based hospital receptionist assistant powered by LangChain, Google Gemini, Hugging Face embeddings, and a FAISS vector store.

The app reads a hospital knowledge-base PDF, splits it into searchable chunks, embeds those chunks, retrieves the most relevant context for a patient query, and asks Gemini to answer using that retrieved information.

## Features

- Hospital receptionist-style responses for patient and visitor queries
- Retrieval augmented generation from `Receptionist_knowledge_base.pdf`
- PDF text extraction with `PyPDF2`
- Text chunking with LangChain text splitters
- Sentence Transformer embeddings using `sentence-transformers/all-MiniLM-L6-v2`
- Local FAISS vector index storage in `faiss_index/`
- FastAPI endpoint for submitting questions

## Project Structure

```text
.
+-- app.py                         # FastAPI app and API route
+-- query_receptionist.py          # Main RAG pipeline and Gemini call
+-- extract_pdf.py                 # Extracts text from the PDF knowledge base
+-- text_splitter.py               # Splits extracted text into LangChain documents
+-- embeddings.py                  # Creates Hugging Face embedding model
+-- vector_store.py                # Creates, saves, loads, and queries FAISS index
+-- prompts.py                     # Receptionist prompts
+-- Receptionist_knowledge_base.pdf
+-- faiss_index/                   # Saved FAISS index files
+-- pyproject.toml                 # Project metadata and dependencies
+-- requirements.txt               # Dependency lock/export file
```

## Requirements

- Python 3.14 or newer, as configured in `pyproject.toml`
- Google Gemini API key
- `uv` or `pip` for dependency installation

## Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

The application loads this value with `python-dotenv` and passes it to `langchain-google-genai`.

## Installation

Using `uv`:

```bash
uv sync
```

Or using `pip`:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run the API

Start the FastAPI server with Uvicorn:

```bash
uvicorn app:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API docs:

```text
http://127.0.0.1:8000/docs
```

## API Usage

### `POST /get-answer`

Accepts a form field named `query` and returns an answer from the receptionist agent.

Example with `curl`:

```bash
curl -X POST http://127.0.0.1:8000/get-answer ^
  -F "query=What are the hospital visiting hours?"
```

Example response:

```json
{
  "answer": "..."
}
```

## How It Works

1. `extract_pdf.py` extracts text from `Receptionist_knowledge_base.pdf`.
2. `text_splitter.py` splits the extracted text into overlapping chunks.
3. `embeddings.py` creates Hugging Face embeddings.
4. `vector_store.py` builds a FAISS vector store and retrieves the top matching chunks.
5. `query_receptionist.py` sends the retrieved context and user query to Gemini.
6. `app.py` exposes the flow through the `/get-answer` endpoint.

## Notes

- The current implementation rebuilds and saves the FAISS index each time `query_receptionist_agent()` runs.
- `faiss_index/` contains the local saved vector database.
- If the knowledge base does not contain an answer, the prompt instructs the assistant to politely say so and recommend contacting a medical professional.
