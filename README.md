# HR RAG Assistant

An HR policy question-answering assistant built with Retrieval-Augmented Generation (RAG).

The project reads HR policy PDF files from the `documents/` folder, converts their text into embeddings with OpenAI, stores those embeddings in a local Qdrant vector database, and answers user questions using the most relevant retrieved policy chunks.

## Purpose

This assistant is designed to help users ask natural-language questions about company HR policies, benefits, reimbursements, tax declarations, insurance, holiday lists, and related internal guidance documents.

The answer flow is:

1. User asks a question.
2. The app creates an embedding for the question.
3. Qdrant searches the locally ingested policy chunks.
4. The most relevant chunks are passed to the OpenAI chat model.
5. The assistant responds only from the retrieved policy context.

## Project Structure

```text
hr-rag-assistant/
├── app.py                 # FastAPI backend with / and /ask endpoints
├── streamlit_app.py       # Streamlit chat UI for asking policy questions
├── ingest.py              # PDF ingestion script for building the Qdrant collection
├── rag.py                 # Retrieval and answer-generation logic
├── config.py              # Environment loading and shared configuration
├── requirements.txt       # Python dependencies
├── package.json           # Placeholder Node package metadata
├── index.html             # Static UI mock; not connected to the Python backend
├── documents/             # Source HR policy PDF files
└── qdrant_data/           # Local Qdrant vector database storage
```

## Prerequisites

- Python 3.10 , 3.11 , 3.12 version
- An OpenAI API key
- HR policy PDF files placed in the `documents/` folder

## Initialization Steps

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

If you want to run the Streamlit UI, install Streamlit as well:

```bash
pip install streamlit
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

The collection name is configured in `config.py`:

```python
COLLECTION_NAME = "hr_policies"
```

### 4. Add policy documents

Place PDF files inside the `documents/` directory. The ingestion script reads all `*.pdf` files recursively from this folder.

### 5. Ingest documents into Qdrant

Run the ingestion script:

```bash
python ingest.py
```

This will:

- Read text from each PDF in `documents/`
- Split the text into overlapping chunks
- Generate OpenAI embeddings using `text-embedding-3-small`
- Store vectors and document metadata in `qdrant_data/`

Re-run this step whenever documents are added, removed, or changed.

## Running the Application

### Option 1: Run the FastAPI backend

```bash
uvicorn app:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

Ask a question through the API:

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the insurance benefits?"}'
```

### Option 2: Run the Streamlit UI

```bash
streamlit run streamlit_app.py
```

Streamlit will print a local browser URL in the terminal.

## Notes

- `qdrant_data/` stores the local vector database. Deleting it removes the ingested index.
- `index.html` is currently a static front-end mock and returns simulated answers. Use `app.py` or `streamlit_app.py` for real RAG answers.
- The assistant is instructed to answer only from retrieved document context. If the answer is not found, it should respond: `I could not find that information.`
