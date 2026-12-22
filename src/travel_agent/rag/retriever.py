
from travel_agent.rag.vector_store import get_vector_store


def search_travel_knowledge(question):

    vector_store = get_vector_store()

    results = vector_store.similarity_search_with_score(
        question,
        k=3
    )

    for document, score in results:

        print("\n------------------------")

        print("Content:")
        print(document.page_content)

        print("\nMetadata:")
        print(document.metadata)

        print("\nDistance:")
        print(score)


if __name__ == "__main__":

    question = "Where can I visit beautiful gardens in Ooty?"

    search_travel_knowledge(question)
