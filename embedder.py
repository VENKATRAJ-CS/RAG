
from sentence_transformers import SentenceTransformer
from typing import List

# Load local embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

model = SentenceTransformer(EMBEDDING_MODEL)


# Generate embeddings for document chunks
def embed_chunks(chunks: List[str]) -> List[List[float]]:

    embeddings = model.encode(
        chunks,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    return embeddings.tolist()


# Generate embedding for user query
def embed_User_query(query: str) -> List[float]:

    embedding = model.encode(query)

    return embedding.tolist()
