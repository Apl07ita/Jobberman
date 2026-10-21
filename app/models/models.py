from app.database import Base
from sqlalchemy.orm import Mapped , mapped_column , relationship
from sqlalchemy import ForeignKey , Date
from typing import List
from datetime import datetime


class Company(Base):
    __tablename__ = 'company_details'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    location: Mapped[str]

    job_applications: Mapped[List['JobApplications']] = relationship(back_populates='company')

    

class JobApplications(Base):
    __tablename__ = 'job_application_table'

    id: Mapped[int] = mapped_column(primary_key=True)
    position: Mapped[str]
    industry: Mapped[str]
    location: Mapped[str]
    date_applied: Mapped[datetime.date] =  mapped_column[Date]
    salary: Mapped[float]
    status:Mapped[str] 
    company_id = mapped_column(ForeignKey('company_details.id'))

    company: Mapped[Company] = relationship(back_populates='job_applications')
