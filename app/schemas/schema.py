from pydantic import BaseModel , Field
from typing import Literal , Optional , Annotated
import datetime


class JobBase(BaseModel):
    position : Annotated[str, Field(..., min_length=2)]
    company: Annotated[str, Field(..., min_length=2)]
    industry: Annotated[str, Field(..., min_length=2)]
    role: str | None = None 
    location: Annotated[str, Field(..., min_length=2)]
    date_posted: datetime.date 
    date_applied: datetime.date 
    connection: str
    salary: Annotated[float, Field(gt=0) ]
    status: Literal['interview', 'rejected', 'ghosted', 'offer']


class JobCreate(JobBase):
    pass

class Job(JobBase):
    jid: int 


class JobUpdate(BaseModel):
    position : Annotated[ Optional[str], Field(..., min_length=2)] = None
    company: Annotated[ Optional[str], Field(..., min_length=2)] = None
    industry: Annotated[ Optional[str], Field(..., min_length=2)]  = None
    role: Optional[str] | None = None 
    location: Annotated[ Optional[str], Field(..., min_length=2)]  = None
    date_posted: Optional[datetime.date]  = None
    date_applied: Optional[datetime.date]   = None
    connection: Optional[str]  = None
    salary: Annotated[Optional[float], Field(gt=0) ]  = None
    status: Literal['interview', 'rejected', 'ghosted', 'offer']
