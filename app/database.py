from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.config import settings



engine = create_engine(
    settings.DATABASE_URL,
    connect_args = {'check_same_thread': False}
)

class Base(DeclarativeBase):
    pass 

def create_db_and_tables():
    Base.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


