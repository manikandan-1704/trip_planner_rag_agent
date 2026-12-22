
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from travel_agent.integrations.gemini import get_gemini_model
from travel_agent.rag.vector_store import get_vector_store
from travel_agent.memory.conversation_history import (
    get_conversation_history,
    add_user_message,
    add_ai_message
)


def get_rag_chain():

    vector_store = get_vector_store()

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    llm = get_gemini_model()

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are a helpful AI travel assistant.

            Answer the user's question using the travel context below.

            Use the conversation history to understand follow-up questions.

            If the answer is not available in the travel context,
            clearly say that you don't have enough information.

            Travel Context:
            {context}
            """
        ),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{question}")
    ])

    return retriever, llm, prompt


def ask_travel_question(question, session_id):

    retriever, llm, prompt = get_rag_chain()

    history = get_conversation_history(session_id)

    documents = retriever.invoke(question)

    context = "\n\n".join(
        document.page_content for document in documents
    )

    messages = prompt.format_messages(
        context=context,
        history=history,
        question=question
    )

    response = llm.invoke(messages)

    answer = response.text

    add_user_message(session_id, question)
    add_ai_message(session_id, answer)

    return answer


if __name__ == "__main__":

    session_id = "user_1"

    question1 = "I'm planning a 3-day trip to Ooty."

    answer1 = ask_travel_question(question1, session_id)

    print("\nUser:", question1)
    print("Assistant:", answer1)

    question2 = "What transportation options are available?"

    answer2 = ask_travel_question(question2, session_id)

    print("\nUser:", question2)
    print("Assistant:", answer2)
