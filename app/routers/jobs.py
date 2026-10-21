from fastapi import APIRouter, HTTPException , status , Depends
from fastapi.encoders import jsonable_encoder
from app.schemas.schema import Job , JobCreate , JobUpdate
from app.models import JobApplications , Company
import datetime 
from typing import List 
from app.services.logger import logger
from app.database import get_db 
from sqlalchemy.orm import Session
from sqlalchemy import select


router = APIRouter(prefix='/jobs',  tags=['jobs'])


fake_job_db = [{ 'jid': 1,  
      'position': 'Junior software engineer',
      'company': 'DoodleBob',
      'industry': 'Tech',
      'role': 'Software engineer',
      'location': 'Denmark',
      'date_posted': '2027-04-02',
      'date_applied': '2027-04-02',
      'connection': 'None',
      'salary': 200000.00,
      'status': 'interview'

    }]

    

@router.get('', response_model=List[Job])
def read_jobs(db: Session = Depends(get_db)):
    logger.info('Request to jobs database')
    stmt = select(JobApplications.position , JobApplications.company)
    applications = db.execute(stmt).all()
    return applications

@router.get('/{jid}', response_model=Job)
def read_job(jid: int):
    logger.info('Retrieving jobs by id')
    try:
        for job in fake_job_db:
            if job['jid'] == jid:
                return job
    except:
        logger.debug(f'Failed to retrive {jid} application data ')
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    


@router.post('/', response_model=Job, status_code=201)
def create_job(job: JobCreate):
    logger.info('Creating new job applications')
    job_dict = job.model_dump()
    job_id =  len(job_dict) + 1

    job_dict['jid'] = job_id

    fake_job_db.append(job_dict)

    return job_dict


@router.patch('/{jid}', response_model=Job)
def update_job(jid: int , update: JobUpdate):
            logger.debug(f'Updating ({jid}) Application data ')
            for i , job in enumerate(fake_job_db):
                 if job['jid'] == jid:
                      stored_job_model = Job(**job)
                      update_data = update.model_dump(exclude_unset=True)
                      updated_job = stored_job_model.model_copy(update=update_data)
                      fake_job_db[i] = jsonable_encoder(updated_job)
            return updated_job
        

@router.delete('/{jid}')
def delete_job(jid: int):
    logger.info('Deleting data')
    for index , job in enumerate(fake_job_db):
        if job.jid == jid:
            job.pop(index)
            return job 
            
    
