import logging

from sqlalchemy import create_engine
from sqlmodel import SQLModel, Session

sqlite_url = "sqlite:///todo.db" # No encryption for now
engine = create_engine(sqlite_url, echo=True) # Create DB if it does not exist

def init_db():
    # This will look for models with table =True and creates the table if it does not exist
    logging.info("Initializing database and tables")
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session






