from pydantic import BaseModel, Field


class ChatRequest(BaseModel):

    session_id: str = Field(
        min_length=1,
        description="Unique conversation session ID"
    )

    message: str = Field(
        min_length=1,
        description="User's travel message"
    )