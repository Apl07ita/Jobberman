from fastapi import APIRouter , HTTPException , status , Depends 
from app.schemas.schema import UserCreate , UserResponse , UserUpdate, Job , StatsResponse
from app.models.models import User ,JobApplications
from app.database import get_db 
from sqlalchemy.orm import Session
from sqlalchemy import select , func , distinct
from typing import List , Optional 


router = APIRouter(prefix='/user' , tags=['user'])



@router.post('', response_model=UserResponse)
def create_user(user_data: UserCreate,db: Session=Depends(get_db)):
    result = db.execute(select(User).where(User.username == user_data.username))
    existing_user = result.scalars().first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='User already exist')

    result = db.execute(select(User).where(User.gmail == user_data.gmail))
    existing_gmail = result.scalars().first()
    if existing_gmail:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Email already exist')
    user = User(**user_data.model_dump())
    
    db.add(user)
    db.commit()
    db.refresh(user)

    return user


@router.get('/{user_id}', response_model=UserResponse)
def get_user(user_id: int , db: Session=Depends(get_db)):
    result = db.execute(select(User).where(User.id == user_id))
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='User Not Found')
    
    return user

@router.get('/{user_id}/applications', response_model=List[Job])
def get_users_application(
                          user_id: int, limit: int =20, db: Session=Depends(get_db),
                          company: Optional[str] = None):
    result = db.execute(select(User).where(User.id == user_id ))
    user = result.scalars().all()
    if not user: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='User Not Found')
    
    if company:
        result = db.execute(select(JobApplications).filter(JobApplications.company == company).where(JobApplications.user_id == user_id ))
        applications = result.scalars().all()
        return applications[:limit]


    result = db.execute(select(JobApplications).where(JobApplications.user_id == user_id ))
    applications = result.scalars().all()
    
    return applications[:limit]

@router.patch('/{user_id}' , response_model=UserResponse)
def update_user_info(user_id: int, update: UserUpdate, db: Session=Depends(get_db)):
    result = db.execute(select(User).where(User.id == user_id ))
    user = result.scalars().first()
    if not user: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    
    update_data = update.model_dump(exclude_unset=True)
    for key , value in update_data.items():
        setattr(user , key , value)

    db.commit()
    db.refresh(user)
    return user



@router.get('/{user_id}/stats', response_model=StatsResponse)
def get_user_stats(user_id: int , db: Session = Depends(get_db)):
    result = db.execute(select(User).where(User.id == user_id ))
    user = result.scalars().first()
    if not user: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='User Not Found')
    
    result = db.execute(select(func.count(JobApplications.id) 
                             ).where(JobApplications.user_id == user_id))

    Total_applications_by_user = result.scalar_one()

    result = db.execute(select
                                               (func.count(JobApplications.id)
                                               ).where(JobApplications.status == 'Pending').where(JobApplications.user_id == user_id))
    
    number_of_pending_applications = result.scalar_one()

    result = db.execute(select
                                               (func.count(JobApplications.id)
                                                ).where(JobApplications.status == 'Ghosted').where(JobApplications.user_id == user_id))
    number_of_ghosted_applications = result.scalar_one()

    result = db.execute(select
                                               (func.count(JobApplications.id)
                                                ).where(JobApplications.status == 'Interview').where(JobApplications.user_id == user_id))
    number_of_interviews = result.scalar_one()

    result = db.execute(select(func.count(JobApplications.id)
                                                ).where(JobApplications.status == 'Offer').where(JobApplications.user_id == user_id))
    number_of_job_offers = result.scalar_one()
    result = db.execute(select
                                               (func.count(JobApplications.company)
                                                ).where(JobApplications.user_id == user_id))
    number_of_companies_applied_to = result.scalar_one()
    
    result = {
        'user_id': user_id,
        'total_number_of_applications': Total_applications_by_user,
        'number_of_pending_appications': number_of_pending_applications,
        'number_of_ghosted_applications': number_of_ghosted_applications,
        'number_of_interviews': number_of_interviews,
        'number_of_job_offers': number_of_job_offers,
        'number_of_companies_applied_to': number_of_companies_applied_to

    }

    return result 
    

@router.delete('/{user_id}')
def delete_user(user_id: int , db: Session=Depends(get_db)):
    result = db.execute(select(User).where(User.id == user_id))
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail='User Not Found') 
    db.delete(user)
    db.commit()
    return {'Ok': True}


    