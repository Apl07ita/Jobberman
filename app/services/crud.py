from app.models.models import User
from app.schemas.schema import UserCreate
from pwdlib import PasswordHash
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

password_hash = PasswordHash.recommended()

def get_user_by_id(db: Session, user_id: int):
    result = db.execute(select(User).where(User.id == user_id)) 
    user = result.scalars().first()
    return user

def get_user_by_username(db: Session, username: str):
    result = db.execute(select(User).where(User.username == username)) 
    user = result.scalars().first()
    return user

def get_user_by_email(db: Session, gmail: str):
    result = db.execute(select(User).where(User.gmail == gmail)) 
    user = result.scalars().first()
    return user

def create_user(db: Session, user: UserCreate):
    hashed_password = password_hash.hash(user.password)
    user = User(username= user.username,
                gmail= user.gmail,
                password= hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)

    return user

def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user:
        return False
    if not password_hash.verify(password, user.password):
        return False 
    return user 

