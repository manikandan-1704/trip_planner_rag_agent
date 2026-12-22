from typing import Literal
from pydantic import BaseModel


class ConversationDecision(BaseModel):

    action: Literal[
        "new_trip",
        "update_trip",
        "travel_question"
    ]