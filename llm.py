import ollama

def query_llm_with_context(query: str, context: str):

    system_content = """
    You are an HR Policy Assistant.

    Answer employee questions using only the HR policy context provided.
    Do not make assumptions or invent information.

    If the answer is not available in the context,
    clearly say that the information is not available
    in the HR policy document.
    """

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": system_content
            },
            {
                "role": "user",
                "content": f"""
                Question: {query}

                HR Policy Context:
                {context}
                """
            }
        ]
    )

    return response["message"]["content"]