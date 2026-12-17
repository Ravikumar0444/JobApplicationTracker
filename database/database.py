from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base

SQLALCHEMY_DATABASE_URL = "postgresql+psycopg2://postgres:Ravi%400123@localhost/job_tracker"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(
                            autocommit = False,
                            autoflush=False,
                            bind = engine
                            )

# Create the Base class
Base = declarative_base()


# Database dependency
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


