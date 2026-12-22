from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from travel_agent.api.schemas import ChatRequest
from travel_agent.services.trip_service import process_message


app = FastAPI(
    title="Personal AI Travel Agent",
    description="AI-powered personal travel planning assistant",
    version="1.0.0"
)


# Allow our React frontend to communicate with the backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/health")
def health_check():

    return {
        "status": "success",
        "message": "Travel Agent API is running"
    }


@app.post("/api/chat")
def chat(request: ChatRequest):

    try:

        response = process_message(
            user_message=request.message,
            session_id=request.session_id
        )

        # Trip planning returns a Pydantic TravelPlan object.
        if hasattr(response, "model_dump"):

            return {
                "type": "travel_plan",
                "data": response.model_dump()
            }

        # General travel questions return text.
        return {
            "type": "message",
            "data": response
        }

    except Exception as error:

        print(f"Error processing chat request: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to process your travel request."
        )