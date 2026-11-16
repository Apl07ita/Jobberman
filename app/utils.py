import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime , timedelta
from fastapi import HTTPException , Depends, status
from fastapi.security import  OAuth2PasswordBearer

from sqlalchemy.orm import Session
from app.database import get_db
from app.services import crud
from app.config import settings




oauth_scheme = OAuth2PasswordBearer(tokenUrl='/user/login')


# def convert_db_user_to_user(db_user: User) -> UserPrivateResponse:
#     return UserPrivateResponse(
#         username = db_user.username,
#         gmail = db_user.gmail,

#     )



def create_jwt_tokens(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRES_MINUTES)
    to_encode.update({'exp': expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY.get_secret_value(), algorithm=settings.ALGORITHM)
    return encoded_jwt

    

def get_current_user(token: str = Depends(oauth_scheme), db: Session = Depends(get_db)):
    crediential_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Could not validate credentials',
                                           headers= {'WWW-Authenticate': 'Bearer'},)
    
    try:
        payload = jwt.decode(token, settings.SECRET_KEY.get_secret_value(), algorithms=[settings.ALGORITHM])
        username: str = payload.get('sub')
        if username is None:
             raise crediential_exception
        
           
        
    except InvalidTokenError:
       raise crediential_exception
    
    db_user = crud.get_user_by_username(db, username=username)
    if db_user is None:
        raise crediential_exception
    return db_user



    