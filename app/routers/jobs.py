from fastapi import APIRouter, HTTPException , status , Depends , Query
from app.schemas.schema import Job , JobCreate , JobUpdate , StatusResponse 
from app.models.models import JobApplications , User
from app.database import get_db 
from sqlalchemy.orm import Session
from sqlalchemy import select 
from app.utils import get_current_user
from typing import Annotated
import logging


logger = logging.getLogger(__name__)
router = APIRouter(prefix='/applications',  tags=['jobs'])


    



@router.get('/{jid}', response_model=Job)
def get_application(jid: int , db: Session = Depends(get_db)):
    result = db.execute(select(JobApplications).where(JobApplications.id == jid))
    application = result.scalars().first()
    if not application:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Application not found')
    return application
    
    


@router.post('/', response_model=Job, status_code=201)
def create_application(current_user: Annotated[User, Depends(get_current_user)],
                       job: JobCreate ,db: Session = Depends(get_db)):
        logger.info('Creating application data')
        if not current_user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found',
                                headers={'WWW-Authenticate': 'Bearer'})
        
        application = JobApplications(position=job.position, 
                                    industry=job.industry,
                                    location= job.location,
                                    date_applied=job.date_applied,
                                    salary=job.salary,
                                    status=job.status,
                                    company=job.company,
                                    user_id= current_user.id
        )
        db.add(application)
        db.commit()
        db.refresh(application)

        return application
        logger.debug('Failed to submit application data')
   


@router.patch('/{jid}', response_model=Job)
def update_user_job_info(current_user: Annotated[User, Depends(get_current_user)],jid: int , update: JobUpdate , db: Session = Depends(get_db)):
            if not current_user:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found',
                            headers={'WWW-Authenticate': 'Bearer'})

            result = db.execute(select(JobApplications).where(JobApplications.id == jid))
            application = result.scalars().first()
            if not application:
                 raise HTTPException(status_code=status.HTTP_404_NOT_FOUND) 
            update_data = update.model_dump(exclude_unset=True)
            for key , value in update_data.items():
                 setattr(application, key , value)
            
            db.commit()
            db.refresh(application)
            return application

        

@router.delete('/{jid}')
def delete_job(current_user: Annotated[User, Depends(get_current_user)],jid: int, db: Session= Depends(get_db)):

    if not current_user:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found',
                            headers={'WWW-Authenticate': 'Bearer'})
    
    result = db.execute(select(JobApplications).where(JobApplications.id == jid))
    application = result.scalars().first()
    if not application:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND) 
    db.delete(application)
    db.commit()
    return {'Ok': True}

    
    
@router.get('/status')
def get_applications_by_status(application_status: StatusResponse  = Query(...) , limit: int =20,db: Session= Depends(get_db)):
     if application_status:
        result = db.execute(select(JobApplications).filter(JobApplications.status == application_status))
        applications = result.scalars().all()
        return applications[:limit]
     

    
