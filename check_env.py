import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")
index_name = os.getenv("PINECONE_INDEX_NAME")

print("API key loaded:", bool(api_key))
print("API key length:", len(api_key) if api_key else 0)
print("Index name:", index_name)