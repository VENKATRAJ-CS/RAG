
import os
from dotenv import load_dotenv
from pinecone import Pinecone

# Load environment variables
load_dotenv()

# Get credentials
api_key = os.getenv("PINECONE_API_KEY")
index_name = os.getenv("PINECONE_INDEX_NAME")

if not api_key:
    raise ValueError("Pinecone API key is missing!")

if not index_name:
    raise ValueError("Pinecone index name is missing!")

# Connect to Pinecone
pc = Pinecone(api_key=api_key)

# Connect to index
index = pc.Index(index_name)

# Test connection
print("Pinecone connected successfully!")

# Display index statistics
stats = index.describe_index_stats()

print("Index statistics:")
print(stats)
