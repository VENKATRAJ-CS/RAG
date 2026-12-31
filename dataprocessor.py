
from pdfreader import read_pdf
from chunker import chunk_pages
from vectorstore import store_in_pinecone

pdf_path = "./resources/HRPolicy.pdf"


def run():

    # Read HR Policy PDF
    pages = read_pdf(pdf_path)

    print(f"Total pages extracted: {len(pages)}")

    # Split PDF text into chunks
    chunks = chunk_pages(
        pages,
        chunk_size=900,
        chunk_overlap=150
    )

    print(f"Total chunks created: {len(chunks)}")

    # Upload text directly to Pinecone
    store_in_pinecone(
        chunks,
        namespace="hr-policy"
    )


if __name__ == "__main__":
    run()
