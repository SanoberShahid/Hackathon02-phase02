from sqlmodel import create_engine, Session
from .config import settings

# Create the database engine
connection_string = str(settings.DATABASE_URL)
engine = create_engine(connection_string, echo=True)

def get_db():
    with Session(engine) as session:
        yield session