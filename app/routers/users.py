from fastapi import APIRouter , HTTPException , status , Depends
from app.schemas.schema import UserCreate , UserResponse , UserUpdate, Job
from app.models.models import User ,JobApplications
from app.database import get_db 
from sqlalchemy.orm import Session
from sqlalchemy import select 
from typing import List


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
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    
    return user

@router.get('/{user_id}/applications', response_model=List[Job])
def get_users_application(user_id: int, db: Session=Depends(get_db)):
    result = db.execute(select(User).where(User.id == user_id ))
    user = result.scalars().all()
    if not user: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    
    result = db.execute(select(JobApplications).where(JobApplications.user_id == user_id ))
    applications = result.scalars().all()
    
    return applications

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


    


    