from fastapi import APIRouter , HTTPException , status , Depends 
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.schema import UserCreate , UserPivateResponse, UserUpdate, Job , StatsResponse , Token
from app.models.models import User ,JobApplications
from app.database import get_db 
from sqlalchemy.orm import Session
from sqlalchemy import select , func 
from app.services import crud
from app.utils import create_jwt_tokens , get_current_user
from typing import List , Optional , Annotated
import logging


logger = logging.getLogger(__name__)
router = APIRouter(prefix='/user' , tags=['user'])



@router.post('/register', response_model=UserPivateResponse)
def create_user(user_data: UserCreate,db: Session=Depends(get_db)):
    logger.info('Creating new user')
    existing_user = crud.get_user_by_username(db, username = user_data.username)
    
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='User already exist')

    existing_gmail =  crud.get_user_by_email(db, gmail = user_data.gmail)
    if existing_gmail:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Email already exist')
    user = crud.create_user(db=db, user=user_data )
    logger.info('Sucessfully created new user')
    return user


@router.post('/login')
def login_for_acess_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.authenticate_user(db , form_data.username, form_data.password)
    logger.debug(f'Starting logging process for {user}')
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Incorrect password or username',
                            headers={'WWW-Authenticate': 'Bearer'})
    
    
    acess_token = create_jwt_tokens(data={'sub': user.username})
    logger.info('Sucessfully logged in ')
    return Token(access_token=acess_token, token_type='bearer')


@router.get('/me', response_model=UserPivateResponse)
def get_user(current_user: Annotated[User, Depends(get_current_user)]) :
    logger.debug(f'Getting personal user information for {current_user.username}')
    if not current_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found',
                            headers={'WWW-Authenticate': 'Bearer'})
    
    return current_user

@router.get('/me/applications', response_model=List[Job])
def get_users_application(
                          current_user: Annotated[User, Depends(get_current_user)], limit: int =20, db: Session=Depends(get_db),
                          company: Optional[str] = None):
    logger.debug(f'Getting personal application data for {current_user.username}')
    if not current_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found',
                            headers={'WWW-Authenticate': 'Bearer'})
    
    if company:
        result = db.execute(select(JobApplications).filter(JobApplications.company == company).where(JobApplications.user_id == current_user.id ))
        applications = result.scalars().all()
        return applications[:limit]


    result = db.execute(select(JobApplications).where(JobApplications.user_id == current_user.id ))
    applications = result.scalars().all()
    
    return applications[:limit]

@router.patch('/me' , response_model=UserPivateResponse)
def update_user_info(current_user: Annotated[User, Depends(get_current_user)],
                      update: UserUpdate, db: Session=Depends(get_db)):
    logger.debug(f'Updating personal user information for {current_user.username} with {update}')
    if not current_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found',
                            headers={'WWW-Authenticate': 'Bearer'})
    
    update_data = update.model_dump(exclude_unset=True)
    for key , value in update_data.items():
        setattr(current_user, key , value)

    db.commit()
    db.refresh(current_user)
    return current_user



@router.get('/me/stats', response_model=StatsResponse)
def get_user_stats(current_user: Annotated[User, Depends(get_current_user)], db: Session = Depends(get_db)):
    if not current_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found',
                            headers={'WWW-Authenticate': 'Bearer'})
    
    result = db.execute(select(func.count(JobApplications.id) 
                             ).where(JobApplications.user_id == current_user.id))
    logger.debug(f'DB query: {result} ')

    Total_applications_by_user = result.scalar_one()

    result = db.execute(select
                                               (func.count(JobApplications.id)
                                               ).where(JobApplications.status == 'Pending').where(JobApplications.user_id == current_user.id))
    logger.debug(f'DB query: {result} ')

    number_of_pending_applications = result.scalar_one()

    result = db.execute(select
                                               (func.count(JobApplications.id)
                                                ).where(JobApplications.status == 'Ghosted').where(JobApplications.user_id == current_user.id))
    logger.debug(f'DB query: {result} ')
    
    number_of_ghosted_applications = result.scalar_one()

    result = db.execute(select
                                               (func.count(JobApplications.id)
                                                ).where(JobApplications.status == 'Interview').where(JobApplications.user_id == current_user.id))
    logger.debug(f'DB query: {result} ')
    number_of_interviews = result.scalar_one()

    result = db.execute(select(func.count(JobApplications.id)
                                                ).where(JobApplications.status == 'Offer').where(JobApplications.user_id == current_user.id))
    logger.debug(f'DB query: {result} ')
    number_of_job_offers = result.scalar_one()
    
    result = db.execute(select
                                               (func.count(JobApplications.company)
                                                ).where(JobApplications.user_id == current_user.id))
    logger.debug(f'DB query: {result} ')

    number_of_companies_applied_to = result.scalar_one()
    
    result = {
        'user_id': current_user.id,
        'total_number_of_applications': Total_applications_by_user,
        'number_of_pending_appications': number_of_pending_applications,
        'number_of_ghosted_applications': number_of_ghosted_applications,
        'number_of_interviews': number_of_interviews,
        'number_of_job_offers': number_of_job_offers,
        'number_of_companies_applied_to': number_of_companies_applied_to

    }
    

    return result 
    

@router.delete('/me')
def delete_user(current_user: Annotated[User, Depends(get_current_user)], db: Session=Depends(get_db)):
    if not current_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='User not found',
                            headers={'WWW-Authenticate': 'Bearer'}) 
    db.delete(current_user)
    db.commit()
    return {'Ok': True}


    