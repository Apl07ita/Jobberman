from pydantic import BaseModel , Field
from typing import Literal , Optional , Annotated
import datetime


class JobBase(BaseModel):
    position : Annotated[str, Field(..., min_length=2)]
    company: Annotated[str, Field(..., min_length=2)]
    industry: Annotated[str, Field(..., min_length=2)]
    location: Annotated[str, Field(..., min_length=2)]
    date_applied: datetime.date 
    salary: Annotated[float, Field(gt=0) ]
    status: Literal['interview', 'rejected', 'ghosted', 'offer']


class JobCreate(JobBase):
    pass

class Job(JobBase):
    id: int 


class JobUpdate(BaseModel):
    position : Annotated[ Optional[str], Field(..., min_length=2)] = None
    company: Annotated[ Optional[str], Field(..., min_length=2)] = None
    industry: Annotated[ Optional[str], Field(..., min_length=2)]  = None
    location: Annotated[ Optional[str], Field(..., min_length=2)]  = None
    date_applied: Optional[datetime.date]   = None
    salary: Annotated[Optional[float], Field(gt=0) ]  = None
    status: Literal['interview', 'rejected', 'ghosted', 'Hired']
