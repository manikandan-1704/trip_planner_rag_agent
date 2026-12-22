
from langchain_chroma import Chroma

from travel_agent.rag.embeddings import get_embedding_model


DB_PATH = "data/vector_db"
COLLECTION_NAME = "travel_knowledge"


def get_vector_store():

    embeddings = get_embedding_model()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    return vector_store
