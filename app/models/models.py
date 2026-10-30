from app.database import Base
from sqlalchemy.orm import Mapped , mapped_column , relationship
from sqlalchemy import ForeignKey , Date , String
from typing import List 
from datetime import datetime

class User(Base):
    __tablename__ = 'users_table'

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(100), unique=True , nullable=False)
    gmail: Mapped[str] = mapped_column(String(100), unique=True , nullable=False)
    age: Mapped[int]
    gender: Mapped[str]

    job_applications: Mapped[List['JobApplications']] = relationship(back_populates='user', cascade= 'all , delete')
    

class JobApplications(Base):
    __tablename__ = 'job_application_table'

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    position: Mapped[str] = mapped_column(String(100),  nullable=False)
    industry: Mapped[str] = mapped_column(String(100),  nullable=False)
    location: Mapped[str] = mapped_column(String(100),  nullable=False)
    date_applied: Mapped[datetime.date] =  mapped_column(Date)
    salary: Mapped[float]
    status:Mapped[str] 
    company: Mapped[str]
    user_id: Mapped[int] = mapped_column(ForeignKey('users_table.id'),  nullable=False, index=True)

    user: Mapped[User] = relationship(back_populates='job_applications')
