
from vectorstore import search_in_pinecone

query = "What is the work timing policy?"

print("Question:", query)

context = search_in_pinecone(query)

print("\nRetrieved HR Policy Context:")
print(context if context else "No matching information found.")
