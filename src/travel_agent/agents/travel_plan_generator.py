
from travel_agent.integrations.gemini import get_gemini_model
from travel_agent.models.travel_plan import TravelPlan


def generate_travel_plan():

    llm = get_gemini_model()

    structured_llm = llm.with_structured_output(TravelPlan)

    response = structured_llm.invoke(
        """
        Create a 3-day travel itinerary for Ooty.

        The total estimated budget should be around ₹10,000.

        Include:
        - Destination
        - Duration
        - Estimated total budget
        - Daily activities
        - Estimated daily expenses
        """
    )

    return response


if __name__ == "__main__":

    plan = generate_travel_plan()

    print(plan)

    print("\nDictionary output:")

    print(plan.model_dump())
