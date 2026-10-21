from fastapi import FastAPI
from app.routers import jobs
from app.services.logger import logger 
from app.database import create_db_and_tables , Base , engine

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(jobs.router)
logger.info('Starting Application')



