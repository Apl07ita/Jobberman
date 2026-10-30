from fastapi import FastAPI , Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from typing import List 
from app.routers import jobs , users
from app.services.logger import logger
from app.schemas.schema import Job
from app.models.models import JobApplications 
from app.database import create_db_and_tables , Base , engine , get_db
import uvicorn

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(jobs.router)
app.include_router(users.router)
logger.info('Starting Application')

@app.get('/', include_in_schema=False ,response_model=List[Job])
def home(limit: int = 20 , db: Session = Depends(get_db)):
    
    stmt = select(JobApplications)
    applications = db.scalars(stmt).all()
    return applications[:limit]








if __name__ == '__main__':
    uvicorn.run("main:app", host= "127.0.0.1", port=8000 , reload=True)


