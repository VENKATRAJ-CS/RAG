
import os
from pathlib import Path
from dotenv import load_dotenv
from pinecone import Pinecone

# Load environment variables
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")

if not PINECONE_API_KEY:
    raise ValueError("PINECONE_API_KEY is missing.")

if not PINECONE_INDEX_NAME:
    raise ValueError("PINECONE_INDEX_NAME is missing.")

# Connect to Pinecone
pinecone_client = Pinecone(api_key=PINECONE_API_KEY)
index = pinecone_client.Index(PINECONE_INDEX_NAME)


# Upload text chunks using Pinecone integrated embedding
def store_in_pinecone(chunks, namespace="hr-policy"):

    if not chunks:
        print("No text chunks found.")
        return

    documents = []

    for i, chunk in enumerate(chunks):
        documents.append({
            "_id": f"hr-policy-{i}",
            "title": "HR Policy",
            "chunk_text": chunk
        })

    response = index.documents.upsert(
        namespace=namespace,
        documents=documents
    )

    print(f"Successfully uploaded {response.upserted_count} documents!")

# Search HR policy documents using Pinecone integrated embedding
def search_in_pinecone(query: str, namespace="hr-policy", top_k=3):

    results = index.documents.search(
        namespace=namespace,
        top_k=top_k,
        score_by=[
            {
                "type": "embed",
                "fields": ["chunk_text"],
                "query": query
            }
        ],
        include_fields=["title", "chunk_text"]
    )

    matched_chunks = []

    for match in results.matches:
        chunk_text = getattr(match, "chunk_text", None)

        # Fallback for SDK responses that expose fields as a dictionary
        if chunk_text is None:
            fields = getattr(match, "fields", {})
            chunk_text = fields.get("chunk_text", "")

        if chunk_text:
            matched_chunks.append(chunk_text)

    return "\n\n".join(matched_chunks)
