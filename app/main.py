from fastapi import FastAPI , Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from typing import List 
from app.routers import jobs , users
from app.config import settings
from app.schemas.schema import Job
from app.models.models import JobApplications 
from app.database import Base , engine , get_db
import uvicorn
from app.logging_config import setup_logging
import logging
import debugpy

setup_logging()

logger = logging.getLogger(__name__)
# Base.metadata.create_all(bind=engine)




app = FastAPI()
app.include_router(jobs.router)
app.include_router(users.router)

logger.info('Application started sucessfully')



@app.get('/', include_in_schema=False ,response_model=List[Job])
def home(limit: int = 20 , db: Session = Depends(get_db)):
    logger.info('Fetching Application data')
    try:
        stmt = select(JobApplications)
        applications = db.scalars(stmt).all()

        return applications[:limit]
    except Exception as e:
        logger.exception('Failed to fetch application', exc_info=True)
        
        
        








if __name__ == '__main__':
    uvicorn.run("main:app", host= "127.0.0.1", port=8000 , reload=True)


