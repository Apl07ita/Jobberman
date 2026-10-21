from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.services.logger import logger


SQLALCHEMY_DATABASE_URL = "sqlite:///./jobs.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args = {'check_same_thread': False}
)

class Base(DeclarativeBase):
    pass 

def create_db_and_tables():
    Base.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)

def get_db():
    try:
        with SessionLocal() as session:
            yield session
    except Exception as e:
        logger.debug(f'Error Connecting to the database: {e}')


