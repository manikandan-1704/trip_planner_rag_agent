
from pydantic import BaseModel


class DailyItinerary(BaseModel):

    day: int

    activities: list[str]

    estimated_expense: float


class TravelPlan(BaseModel):

    destination: str

    duration: int

    estimated_budget: float

    itinerary: list[DailyItinerary]
