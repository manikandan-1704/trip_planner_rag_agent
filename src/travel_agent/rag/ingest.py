
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL

from travel_agent.rag.document_loader import load_documents
from travel_agent.rag.text_splitter import split_documents
from travel_agent.rag.vector_store import get_vector_store


def ingest_documents():

    print("Loading travel documents...")

    documents = load_documents()

    print(f"Loaded documents: {len(documents)}")

    print("Splitting documents...")

    chunks = split_documents(documents)

    print(f"Created chunks: {len(chunks)}")

    print("Connecting to ChromaDB...")

    vector_store = get_vector_store()

    ids = []

    for chunk in chunks:

        source = chunk.metadata["source"]
        page = chunk.metadata.get("page", 0)
        content = chunk.page_content

        unique_text = (
            f"{chunk.metadata['destination']}:"
            f"{source}:{page}:{content}"
        )

        ids.append(str(uuid5(NAMESPACE_URL, unique_text)))

    print("Storing embeddings in ChromaDB...")

    vector_store.add_documents(
        documents=chunks,
        ids=ids
    )

    print("Ingestion completed successfully!")


if __name__ == "__main__":

    ingest_documents()
