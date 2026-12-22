
from langchain_core.tools import tool


@tool
def calculate_budget(
    food_cost: float,
    hotel_cost: float,
    transport_cost: float
) -> str:
    """
    Calculate the estimated total travel budget.

    Args:
        food_cost: Total estimated food expenses.
        hotel_cost: Total estimated hotel expenses.
        transport_cost: Total estimated transport expenses.
    """

    total = food_cost + hotel_cost + transport_cost

    return f"Estimated total travel budget: ₹{total:.2f}"
