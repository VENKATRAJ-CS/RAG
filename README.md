# RAG HR Assistant

A Retrieval-Augmented Generation (RAG) application that answers employee questions using information retrieved from an HR policy PDF.

The project combines **Pinecone** for document storage and semantic retrieval with **Ollama (Llama 3.2 3B)** for locally generated answers.

## My learning journey

This is my **first hands-on project exploring Retrieval-Augmented Generation (RAG)**. I started this project to understand how modern AI applications can use information from a specific set of documents instead of relying only on a language model's pre-trained knowledge.

While building it, I learned the basic RAG workflow step by step: extracting text from a PDF, splitting the text into chunks, creating and storing embeddings, retrieving relevant content for a question, and passing that content to a language model to generate an answer.

I also gained practical experience with these tools and concepts:

- **RAG:** Learned how retrieval and generation work together to answer questions using a document as the knowledge source.
- **Pinecone:** Learned how to create and use a vector database, store document chunks, and retrieve relevant information through semantic search. I used Pinecone's integrated embedding model, `llama-text-embed-v2`.
- **Ollama:** Learned how to run a language model locally and connect it to a Python application.
- **Llama 3.2 (3B):** Used this model through Ollama to generate answers from the context retrieved from Pinecone.
- **Python:** Practised connecting the different components and organising the application into separate modules.

This project was also a learning experience in troubleshooting and integration. I worked through issues with package setup, API credentials, Pinecone integration, and connecting the retrieval pipeline to a local language model. Moving the answer-generation step to Ollama helped me continue experimenting without depending on a paid OpenAI API.

The project is a learning prototype, and I plan to improve it further by adding a chat interface, better retrieval evaluation, and more robust handling of document updates.

## Features

- Extracts text from an HR policy PDF.
- Splits extracted text into smaller chunks.
- Stores HR policy chunks in Pinecone.
- Uses Pinecone integrated embeddings (`llama-text-embed-v2`) for semantic search.
- Retrieves relevant policy content for an employee's question.
- Uses the locally running Ollama model `llama3.2:3b` to generate an answer from the retrieved context.
- Instructs the model not to invent policy details that are not present in the retrieved context.

## Project workflow

```text
HR Policy PDF
     |
     v
PDF Text Extraction (pdfreader.py)
     |
     v
Text Chunking (chunker.py)
     |
     v
Pinecone Integrated Embeddings
     |
     v
Pinecone Vector Storage
     |
     v
Employee Question
     |
     v
Pinecone Retrieval
     |
     v
Ollama - Llama 3.2 (3B)
     |
     v
Context-based HR Answer
```

## Technology stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Vector database | Pinecone |
| Embedding model | `llama-text-embed-v2` (Pinecone integrated embedding) |
| Local language model | Ollama `llama3.2:3b` |
| PDF processing | pypdf |
| Environment variables | python-dotenv |
| Operating system used | Windows |

## Project structure

```text
RAG_HR_ASSISTANT/
│
├── resources/
│   └── HRPolicy.pdf
│
├── .env                 # Local credentials; do not commit
├── .gitignore
├── requirements.txt
├── pdfreader.py         # Extracts text from the HR policy PDF
├── chunker.py           # Splits text into chunks
├── dataprocessor.py     # Processes the PDF and uploads chunks
├── vectorstore.py       # Pinecone connection, storage and retrieval
├── embedder.py          # Earlier embedding implementation; not required
│                        # by the current Pinecone integrated-embedding flow
├── llm.py               # Calls the local Ollama model
├── QueryProcessor.py    # Runs retrieval and answer generation
├── test_pinecone.py     # Checks Pinecone connection and index statistics
└── test_retrieval.py    # Tests HR policy retrieval
```

The exact files in your local folder may differ. Keep this section in sync if you add, remove, or rename files.

## Prerequisites

Install or configure the following:

1. Python 3.10 or later.
2. A Pinecone account and an index configured for integrated embedding.
3. Ollama for Windows.
4. The Ollama model `llama3.2:3b`.

The Pinecone index used during development was named `rag-hr-local`, with the integrated embedding model `llama-text-embed-v2` and a `chunk_text` field enabled for dense embedding and full-text search.

## Setup

### 1. Open the project folder

```cmd
cd /d "D:\RAG\Chat bot\RAG_HR_ASSISTANT"
```

### 2. Create and activate a virtual environment (recommended)

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Python dependencies

```cmd
pip install -r requirements.txt
pip install ollama
```

If `requirements.txt` does not yet contain all dependencies used by the project, install the missing packages as needed. Common packages include:

```cmd
pip install pinecone python-dotenv pypdf
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_INDEX_NAME=rag-hr-local
```

Replace the placeholder with your own Pinecone API key. **Never publish your real API key.**

The current local Ollama setup does not require an OpenAI API key.

### 5. Start and test Ollama

On Windows, if the `ollama` command is not available in PATH, use the full executable path:

```cmd
"%LOCALAPPDATA%\Programs\Ollama\ollama.exe" --version
"%LOCALAPPDATA%\Programs\Ollama\ollama.exe" pull llama3.2:3b
"%LOCALAPPDATA%\Programs\Ollama\ollama.exe" run llama3.2:3b
```

At the Ollama prompt, enter a test question, then type `/bye` to exit.

Ollama must be running and accessible when the Python application calls it. If the Ollama desktop application/service is not already running, start Ollama before running the project.

## Run the application

### 1. Process and upload the HR policy PDF

Make sure the PDF exists at:

```text
resources/HRPolicy.pdf
```

Then run:

```cmd
python dataprocessor.py
```

This extracts the PDF text, creates chunks, and uploads them to the configured Pinecone index.

### 2. Test the Pinecone connection

```cmd
python test_pinecone.py
```

### 3. Test document retrieval

```cmd
python test_retrieval.py
```

### 4. Ask the HR Assistant a question

```cmd
python QueryProcessor.py
```

The current query can be changed in the `if __name__ == "__main__":` section of `QueryProcessor.py`.

## Example

**Question**

```text
What is the work timing policy?
```

**Example answer based on the HR policy context retrieved during development**

- Standard working hours are Monday to Friday, 9:00 AM to 6:00 PM, including a one-hour lunch break.
- Saturdays and Sundays are weekly off unless business requirements require otherwise.
- Employees must record attendance daily.
- Late arrival beyond 15 minutes requires prior notification to the reporting manager.

Answers depend on the contents of the HR policy PDF and the chunks retrieved from Pinecone.

## Important notes

- This is a RAG application: the model receives retrieved HR policy context along with the employee's question.
- The model is instructed to answer using the supplied context. Retrieval quality and model behaviour should still be tested; this does not guarantee that every answer is correct.
- If the HR policy PDF changes, run `dataprocessor.py` again to upload the updated chunks.
- The current ingestion code may use fixed document IDs. Re-ingestion should be checked to ensure old chunks are replaced or removed when the source PDF changes.
- Keep API keys and other secrets in `.env`, not in source code or GitHub.
- Do not upload `.env` to GitHub. Confirm that `.gitignore` excludes it.

## Troubleshooting

### `ollama` is not recognized

Use the full executable path:

```cmd
"%LOCALAPPDATA%\Programs\Ollama\ollama.exe" run llama3.2:3b
```

### Ollama connection error

Start the Ollama application/service and verify that the model is installed:

```cmd
"%LOCALAPPDATA%\Programs\Ollama\ollama.exe" list
```

### Pinecone API key missing

Check that `.env` exists in the project root and contains `PINECONE_API_KEY` and `PINECONE_INDEX_NAME`. Do not share the actual key.

### No relevant HR context found

Check that `resources/HRPolicy.pdf` exists, run `python dataprocessor.py`, and then test retrieval with `python test_retrieval.py`.

## Future improvements

- Build a Streamlit chat interface.
- Add multi-turn conversation history.
- Display the retrieved policy passages as answer references.
- Add document update and deletion handling.
- Add automated tests for retrieval and answer quality.
- Add access control and audit logging before using real employee data.

## Author

**Venkatraj S. R.**

---

*This project is intended for learning and demonstration. Verify HR policy answers against the official policy document before making employment decisions.*
