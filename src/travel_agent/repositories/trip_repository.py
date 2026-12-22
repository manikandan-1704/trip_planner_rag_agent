from travel_agent.database.connection import SessionLocal
from travel_agent.database.models import (
    ConversationSession,
    TripRequestRecord
)


def get_trip_request(session_id: str, status: str):

    with SessionLocal() as db:

        trip = db.query(TripRequestRecord).filter(
            TripRequestRecord.session_id == session_id,
            TripRequestRecord.status == status
        ).first()

        if trip is None:
            return None

        return {
            "destination": trip.destination,
            "duration": trip.duration,
            "number_of_travelers": trip.number_of_travelers,
            "budget": float(trip.budget) if trip.budget is not None else None
        }


def save_trip_request(session_id: str, trip_data: dict, status: str):

    with SessionLocal() as db:

        try:

            session = db.get(ConversationSession, session_id)

            if session is None:

                from datetime import datetime, timezone

                session = ConversationSession(
                    session_id=session_id,
                    created_at=datetime.now(timezone.utc)
                )

                db.add(session)
                db.flush()

            trip = db.query(TripRequestRecord).filter(
                TripRequestRecord.session_id == session_id,
                TripRequestRecord.status == status
            ).first()

            if trip is None:

                trip = TripRequestRecord(
                    session_id=session_id,
                    status=status
                )

                db.add(trip)

            trip.destination = trip_data.get("destination")
            trip.duration = trip_data.get("duration")
            trip.number_of_travelers = trip_data.get(
                "number_of_travelers", 1
            )
            trip.budget = trip_data.get("budget")

            db.commit()

        except Exception:

            db.rollback()
            raise


def delete_trip_request(session_id: str, status: str):

    with SessionLocal() as db:

        db.query(TripRequestRecord).filter(
            TripRequestRecord.session_id == session_id,
            TripRequestRecord.status == status
        ).delete()

        db.commit()