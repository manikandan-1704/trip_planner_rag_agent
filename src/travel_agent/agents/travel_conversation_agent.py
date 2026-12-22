from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from travel_agent.integrations.gemini import get_gemini_model

from travel_agent.tools.travel_knowledge_tool import search_travel_knowledge
from travel_agent.tools.weather_tool import get_weather
from travel_agent.tools.budget_tool import calculate_budget


_agent = None


def get_travel_conversation_agent():

    global _agent

    if _agent is None:

        llm = get_gemini_model()

        tools = [
            search_travel_knowledge,
            get_weather,
            calculate_budget
        ]

        _agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt="""
            You are a helpful personal travel assistant.

            Answer the user's travel-related questions.

            Use search_travel_knowledge for destination-specific
            information.

            Use get_weather when the user asks about weather.

            Use calculate_budget when the user asks for
            a budget calculation.

            Use conversation history to understand references
            such as "there", "that place", and "those attractions".

            Do not invent travel facts, prices or weather information.

            Give clear and useful answers.
            """,
            checkpointer=InMemorySaver()
        )

    return _agent