
from langchain_core.tools import tool

from travel_agent.rag.vector_store import get_vector_store


@tool
def search_travel_knowledge(question: str) -> str:
    """
    Search the travel knowledge database for information
    about destinations, tourist attractions, transportation
    and travel activities.

    Args:
        question: The travel-related question to search for.
    """

    vector_store = get_vector_store()

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    documents = retriever.invoke(question)

    if not documents:
        return "No relevant travel information was found."

    context = "\n\n".join(
        document.page_content for document in documents
    )

    return context
