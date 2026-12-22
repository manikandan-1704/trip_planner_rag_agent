from travel_agent.agents.travel_agent import get_trip_planning_agent
from travel_agent.models.trip_request import TripRequest


def plan_trip(trip_request: TripRequest, session_id: str):

    agent = get_trip_planning_agent()

    config = {
        "configurable": {
            "thread_id": session_id
        }
    }

    prompt = f"""
    Create a travel plan using these requirements:

    Destination: {trip_request.destination}
    Duration: {trip_request.duration} days
    Number of travelers: {trip_request.number_of_travelers}
    Total budget: ₹{trip_request.budget}

    Requirements:
    - Create an itinerary for the specified number of days.
    - Consider the number of travelers when estimating expenses.
    - Keep the estimated total budget within the user's budget.
    - Use the available travel tools for relevant information.
    - Do not invent prices or travel facts.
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

    return response["structured_response"]