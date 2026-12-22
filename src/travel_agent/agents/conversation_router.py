from travel_agent.integrations.gemini import get_gemini_model
from travel_agent.models.conversation_decision import ConversationDecision


def classify_message(
    user_message: str,
    current_trip=None,
    conversation_history=None,
    pending_trip=None
):

    llm = get_gemini_model()

    structured_llm = llm.with_structured_output(
        ConversationDecision
    )

    history_text = ""

    if conversation_history:
        for message in conversation_history[-6:]:
            history_text += (
                f"{message['role']}: {message['content']}\n"
            )

    prompt = f"""
    You are a conversation router for a personal travel assistant.

    Pending trip requirements:
    {pending_trip}
    If pending trip requirements exist and the user is
      answering a question about missing trip details,
      classify the message as new_trip.

      A short answer such as "Ooty", "3 days",
      or "₹10,000" can be an answer to a pending
      trip-planning question.

      Do not treat such answers as new independent
      travel requests.
   
    Recent conversation:
    {history_text}

    Current trip requirements:
    {current_trip}

    Latest user message:
    {user_message}

    Classify the latest message:

    1. new_trip:
       The user explicitly wants to create a new trip
       or asks you to plan an itinerary.

    2. update_trip:
       The user wants to change requirements of an
       existing trip.

    3. travel_question:
       The user asks a travel question or provides
       information in response to a previous clarification.

    IMPORTANT RULES:

    - Always consider recent conversation history.
    - Always check pending trip requirements first.

    - If pending trip requirements exist and the user
      provides information that fills a missing field,
      classify the message as new_trip.

    - This applies even when the user sends a short reply
      such as "Ooty", "4 days", or "₹10,000".

    - Do not treat a clarification response as an
      independent new trip request.

    - If no pending trip exists, use conversation history
      and the latest message to determine the user's intent.

    - A destination name alone does not mean the user
      wants to create a new trip.
    Return the appropriate action.
    """

    decision = structured_llm.invoke(prompt)

    return decision.action