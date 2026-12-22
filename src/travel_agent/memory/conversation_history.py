
from langchain_core.messages import HumanMessage, AIMessage


conversation_histories = {}


def get_conversation_history(session_id):

    if session_id not in conversation_histories:
        conversation_histories[session_id] = []

    return conversation_histories[session_id]


def add_user_message(session_id, message):

    history = get_conversation_history(session_id)

    history.append(
        HumanMessage(content=message)
    )


def add_ai_message(session_id, message):

    history = get_conversation_history(session_id)

    history.append(
        AIMessage(content=message)
    )
