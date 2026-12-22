from travel_agent.database.connection import Base, engine
from travel_agent.database import models


def create_tables():

    Base.metadata.create_all(bind=engine)

    print("Database tables created successfully")


if __name__ == "__main__":
    create_tables()