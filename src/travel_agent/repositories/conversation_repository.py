from datetime import datetime, timezone

from sqlalchemy import select

from travel_agent.database.connection import SessionLocal
from travel_agent.database.models import (
    ConversationSession,
    ConversationMessage
)


def get_or_create_session(session_id: str):

    with SessionLocal() as db:

        session = db.get(ConversationSession, session_id)

        if session is None:

            session = ConversationSession(
                session_id=session_id,
                created_at=datetime.now(timezone.utc)
            )

            db.add(session)
            db.commit()

        return session


def save_message(session_id: str, role: str, content: str):

    with SessionLocal() as db:

        try:

            session = db.get(ConversationSession, session_id)

            if session is None:

                session = ConversationSession(
                    session_id=session_id,
                    created_at=datetime.now(timezone.utc)
                )

                db.add(session)
                db.flush()

            message = ConversationMessage(
                session_id=session_id,
                role=role,
                content=content,
                created_at=datetime.now(timezone.utc)
            )

            db.add(message)
            db.commit()

        except Exception:

            db.rollback()
            raise


def get_conversation_history(session_id: str):

    with SessionLocal() as db:

        statement = (
            select(ConversationMessage)
            .where(ConversationMessage.session_id == session_id)
            .order_by(
                ConversationMessage.created_at,
                ConversationMessage.id
            )
        )

        messages = db.scalars(statement).all()

        history = []

        for message in messages:

            history.append({
                "role": message.role,
                "content": message.content
            })

        return history