# setup database connection pool
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

SQLALCHEMY_DATABASE_URL = f'postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'

# create connection to PostgreSQL database
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# create session factory for database interactions/ doesnt create a session until SessionLoacal() is called
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class that all models will inherit from
Base = declarative_base()

# Dependency
def get_db():
    # create actual session and return it to endpoint function
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
