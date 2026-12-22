from datetime import datetime

from sqlalchemy import String, Text, Integer, Numeric, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import UniqueConstraint


from travel_agent.database.connection import Base


class ConversationSession(Base):

    __tablename__ = "conversation_sessions"

    session_id: Mapped[str] = mapped_column(
        String(100),
        primary_key=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )


class ConversationMessage(Base):

    __tablename__ = "conversation_messages"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    session_id: Mapped[str] = mapped_column(
        String(100),
        ForeignKey("conversation_sessions.session_id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    role: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    content: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )


class TripRequestRecord(Base):

    __tablename__ = "trip_requests"

    __table_args__ = (
        UniqueConstraint(
            "session_id",
            "status",
            name="uq_trip_session_status"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    session_id: Mapped[str] = mapped_column(
        String(100),
        ForeignKey("conversation_sessions.session_id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    destination: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True
    )

    duration: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    number_of_travelers: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1
    )

    budget: Mapped[float | None] = mapped_column(
        Numeric(12, 2),
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="pending"
    )