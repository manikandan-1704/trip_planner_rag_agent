from pydantic import BaseModel, Field


class TripRequestDraft(BaseModel):

    destination: str | None = None

    duration: int | None = Field(
        default=None,
        ge=1
    )

    number_of_travelers: int | None = Field(
        default=None,
        ge=1
    )

    budget: float | None = Field(
        default=None,
        gt=0
    )