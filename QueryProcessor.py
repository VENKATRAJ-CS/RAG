
from vectorstore import search_in_pinecone
from llm import query_llm_with_context


def process_user_query(query: str):

    print("\nSearching HR policy documents...")

    # Retrieve relevant chunks from Pinecone
    matched_chunks = search_in_pinecone(query)

    if not matched_chunks:
        print("No relevant HR policy information found.")
        return

    print("\nRelevant HR context retrieved!")

    # Generate answer using retrieved context
    generated_response = query_llm_with_context(
        query,
        matched_chunks
    )

    print("\nHR Assistant:")
    print(generated_response)


if __name__ == "__main__":

    #user_query = "What is the work timing policy?"
    #user_query ="How many days of paid leave are allowed ?"
    #user_query = "what is the employee attendance policy?"
    #user_query = "what is the overtime policy?"
    user_query = "what is capital of tamil nadu?

    process_user_query(user_query)
