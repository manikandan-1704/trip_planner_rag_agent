
from pydantic import BaseModel, Field


class TripRequest(BaseModel):

    destination: str = Field(
        description="Travel destination"
    )

    duration: int = Field(
        ge=1,
        description="Number of travel days"
    )

    number_of_travelers: int = Field(
        default=1,
        ge=1,
        description="Number of people travelling"
    )

    budget: float = Field(
        gt=0,
        description="Total travel budget in INR"
    )
