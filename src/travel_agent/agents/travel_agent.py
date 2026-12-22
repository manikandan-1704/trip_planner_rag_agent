
from langchain.agents import create_agent

from travel_agent.integrations.gemini import get_gemini_model
from travel_agent.tools.budget_tool import calculate_budget
from travel_agent.tools.travel_knowledge_tool import search_travel_knowledge
from travel_agent.tools.weather_tool import get_weather
from langgraph.checkpoint.memory import InMemorySaver
from travel_agent.models.travel_plan import TravelPlan

_agent = None

def get_travel_agent():

    llm = get_gemini_model()

    tools = [
        calculate_budget,
        search_travel_knowledge,
        get_weather
    ]

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="""
        You are a helpful AI travel assistant.

        Help users plan their trips.

        Available tools:

        1. calculate_budget:
        Use this to calculate travel expenses.

        2. search_travel_knowledge:
        Use this to find information about destinations,
        tourist attractions, transportation and activities.

        3. get_weather:
        Use this to retrieve weather information for a destination.

        Use the appropriate tool whenever the user needs
        travel information or a budget calculation.
        For follow-up questions, use conversation history
        to understand the context before selecting a tool.

        Explain the results clearly to the user.

        For destination-specific travel information:
        - Always use search_travel_knowledge.
        - Base destination recommendations on the information returned by the tool.
        - Do not invent attractions, prices, distances, timings, or other facts.
        - If the knowledge database does not contain the requested information,
        clearly tell the user that the information is unavailable.
        """,
        checkpointer=InMemorySaver()
    )

    return agent

def get_trip_planning_agent():

    global _agent

    if _agent is None:

        llm = get_gemini_model()

        tools = [
            calculate_budget,
            search_travel_knowledge,
            get_weather
        ]

        _agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt="""
            You are a personal AI travel planning assistant.

            Create travel plans based on the user's requirements.

            Use available tools for relevant travel information.

            Do not invent travel facts or prices.

            Respect the user's budget and travel duration.
            """,
            response_format=TravelPlan,
            checkpointer=InMemorySaver()
        )

    return _agent

if __name__ == "__main__":

    agent = get_trip_planning_agent()

    config = {
        "configurable": {
            "thread_id": "user_1"
        }
    }

    # response = agent.invoke(
    #     {
    #         "messages": [
    #             {
    #                 "role": "user",
    #                 "content": "I'm planning a 3-day trip to Ooty."
    #             }
    #         ]
    #     },
    #     config=config
    # )

    # response = agent.invoke(
    #     {
    #         "messages": [
    #             {
    #                 "role": "user",
    #                 "content": "What places should I visit there?"
    #             }
    #         ]
    #     },
    #     config=config
    # )

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "Plan a 3-day trip to Ooty under ₹10,000."
                }
            ]
        },
        config=config
    )

    plan = response["structured_response"]
    print(plan)

    print(plan.model_dump())
    print(response["messages"][-1].content)
    print("\nTotal messages:", len(response["messages"]))

    for message in response["messages"]:
        print(type(message).__name__)
    print("\nAI Travel Agent:")
    for message in response["messages"]:

        print("\n-------------------------")
        print("Message type:", type(message).__name__)
        print("Content:", message.content)

        if hasattr(message, "tool_calls"):
            print("Tool calls:", message.tool_calls)
