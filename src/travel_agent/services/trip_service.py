from urllib import response

from travel_agent.integrations.gemini import get_gemini_model
from travel_agent.models.trip_request import TripRequest
from travel_agent.agents.trip_planner import plan_trip
from travel_agent.models.trip_update import TripUpdate
from travel_agent.agents.conversation_router import classify_message
from travel_agent.agents.travel_conversation_agent import (
    get_travel_conversation_agent
)
from travel_agent.models.trip_request_draft import TripRequestDraft
import json
from travel_agent.repositories.conversation_repository import (
    get_conversation_history,
    save_message
)
from travel_agent.repositories.trip_repository import (
    get_trip_request,
    save_trip_request,
    delete_trip_request
)


active_trip_requests = {}
conversation_histories = {}
pending_trip_requests = {}

def extract_trip_request(user_message: str) -> TripRequest:

    llm = get_gemini_model()

    structured_llm = llm.with_structured_output(TripRequest)

    trip_request = structured_llm.invoke(user_message)

    return trip_request

def extract_trip_request_draft(user_message: str):

    llm = get_gemini_model()

    structured_llm = llm.with_structured_output(
        TripRequestDraft
    )

    prompt = f"""
    Extract travel requirements explicitly mentioned
    in the user's latest message.

    Fields:
    - destination
    - duration
    - number_of_travelers
    - budget

    If a field is not mentioned, return null.

    Do not invent missing information.

    User message:
    {user_message}
    """

    return structured_llm.invoke(prompt)

def get_missing_trip_question(trip_data: dict):

    if not trip_data.get("destination"):
        return "Which destination would you like to visit?"

    if not trip_data.get("duration"):
        return "How many days are you planning to travel?"

    if not trip_data.get("budget"):
        return "What is your approximate total travel budget?"

    return None


def handle_trip_request(user_message: str, session_id: str):

    # Get existing pending trip from PostgreSQL
    trip_data = get_trip_request(session_id, "pending")

    if trip_data is None:
        trip_data = {}

    # Extract explicitly provided trip details
    extracted_data = extract_trip_request_draft(user_message)

    # Merge new details into existing details
    new_data = extracted_data.model_dump(exclude_none=True)

    trip_data.update(new_data)

    # Check which required details are missing
    missing_question = get_missing_trip_question(trip_data)

    # If details are missing, save and ask the user
    if missing_question:

        save_trip_request(
            session_id=session_id,
            trip_data=trip_data,
            status="pending"
        )

        return missing_question

    # All required details are available
    trip_request = TripRequest(**trip_data)

    # Save as active trip
    save_trip_request(
        session_id=session_id,
        trip_data=trip_request.model_dump(),
        status="active"
    )

    # Remove pending request
    delete_trip_request(session_id, "pending")

    # Generate travel plan
    return plan_trip(trip_request, session_id)

def update_trip_request(user_message: str, session_id: str):

    current_trip = get_trip_request(session_id, "active")

    if not current_trip:
        return "No existing trip found for this session."

    llm = get_gemini_model()

    structured_llm = llm.with_structured_output(TripUpdate)

    prompt = f"""
    Current trip requirements:
    {current_trip}

    User's latest message:
    {user_message}

    Extract only the trip requirements that the user explicitly wants to change.

    For unchanged fields, return null.
    Do not invent or change other requirements.
    """

    trip_update = structured_llm.invoke(prompt)

    changes = trip_update.model_dump(exclude_none=True)

    updated_data = current_trip.copy()
    updated_data.update(changes)

    updated_trip = TripRequest(**updated_data)

    save_trip_request(
        session_id,
        updated_trip.model_dump(),
        "active"
    )

    return plan_trip(updated_trip, session_id)
def answer_travel_question(user_message: str, session_id: str):

    agent = get_travel_conversation_agent()

    config = {
        "configurable": {
            "thread_id": session_id
        }
    }

    # Retrieve active trip from PostgreSQL
    current_trip = get_trip_request(session_id, "active")

    prompt = user_message

    if current_trip:

        prompt = f"""
        Current trip requirements:
        {current_trip}

        User's question:
        {user_message}
        """

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        },
        config=config
    )

    return response["messages"][-1].content

def process_message(user_message: str, session_id: str):

    # 1. Get previous conversation from PostgreSQL
    history = get_conversation_history(session_id)

    # 2. Get current trip information
    current_trip = get_trip_request(session_id, "active")
    pending_trip = get_trip_request(session_id, "pending")
    # 3. Understand what the user wants
    action = classify_message(
        user_message=user_message,
        current_trip=current_trip,
        conversation_history=history,
        pending_trip=pending_trip
    )

    # 4. Route the message
    if action == "new_trip":

        response = handle_trip_request(
            user_message,
            session_id
        )

    elif action == "update_trip":

        response = update_trip_request(
            user_message,
            session_id
        )

    else:

        response = answer_travel_question(
            user_message,
            session_id
        )

    # 5. Save the user message
    save_message(
        session_id=session_id,
        role="user",
        content=user_message
    )

    # 6. Convert the assistant response into text for storage
    if hasattr(response, "model_dump"):

        assistant_content = json.dumps(
            response.model_dump(),
            ensure_ascii=False,
            default=str
        )

    else:

        assistant_content = str(response)

    # 7. Save the assistant response
    save_message(
        session_id=session_id,
        role="assistant",
        content=assistant_content
    )

    return response