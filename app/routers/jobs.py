from fastapi import APIRouter, HTTPException , status , Depends , Query
from app.schemas.schema import Job , JobCreate , JobUpdate , StatusResponse
from app.models.models import JobApplications , User
from typing import List 
from app.services.logger import logger
from app.database import get_db 
from sqlalchemy.orm import Session
from sqlalchemy import select 


router = APIRouter(prefix='/jobs',  tags=['jobs'])


    



@router.get('/{jid}', response_model=Job)
def get_application(jid: int , db: Session = Depends(get_db)):
    logger.info('Retrieving jobs by id')
    result = db.execute(select(JobApplications).where(JobApplications.jid == jid))
    application = result.scalars().first()
    if not application:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return application
    
    


@router.post('/', response_model=Job, status_code=201)
def create_application(job: JobCreate ,db: Session = Depends(get_db)):
    logger.info('Creating new job applications')

    result = db.execute(select(User).where(User.id == job.user_id ))
    user = result.scalars().first()
    if not user: 
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,  detail= 'User not found')

    
    application = JobApplications(position=job.position, 
                                  industry=job.industry,
                                  location= job.location,
                                  date_applied=job.date_applied,
                                  salary=job.salary,
                                  status=job.status,
                                  company=job.company,
                                  user_id= job.user_id
    )
    db.add(application)
    db.commit()
    db.refresh(application)

    return application


@router.patch('/jid}', response_model=Job)
def update_user_job_info(jid: int , update: JobUpdate , db: Session = Depends(get_db)):
            logger.debug(f'Updating (ID:{JobApplications.user_id}) Application data ')
            result = db.execute(select(User).where(User.id == update.user_id ))
            user = result.scalars().all()
            if not user: 
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= 'User not found')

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
def delete_job(jid: int, db: Session= Depends(get_db)):
    logger.info('Deleting data')
    result = db.execute(select(JobApplications).where(JobApplications.id == jid))
    application = result.scalars().first()
    if not application:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND) 
    db.delete(application)
    db.commit()
    return {'Ok': True}

    
    
@router.get('/applications/status')
def get_applications_by_status(application_status: StatusResponse  = Query(...) , limit: int =20,db: Session= Depends(get_db)):
     if application_status:
        result = db.execute(select(JobApplications).filter(JobApplications.status == application_status))
        applications = result.scalars().all()
        return applications[:limit]
    
