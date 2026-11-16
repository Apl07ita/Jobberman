from pydantic import BaseModel , Field , ConfigDict , EmailStr
from typing import Literal , Optional , Annotated  , List
import datetime
from app.models.models import JobApplications ,User
from enum import Enum



class UserBase(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    
    username: Annotated[str , Field(min_length=2)]
    gmail: EmailStr
    

class UserInDb(UserBase):
    hashed_password: str
    
class UserPublicResponse(BaseModel):
    username: Annotated[str , Field(min_length=2)]

class UserPivateResponse(UserBase):
    id: int
   

class UserCreate(BaseModel):
    username: str
    gmail: EmailStr
   
    password: str 

class StatsResponse(BaseModel):
    user_id: int
    total_number_of_applications: int
    number_of_pending_appications: int
    number_of_ghosted_applications: int
    number_of_interviews: int
    number_of_job_offers: int
    number_of_companies_applied_to: int

class StatusResponse(str , Enum):
    Pending = 'Pending'
    Interview = 'Interview'
    Ghosted = 'Ghosted'
    Offer = 'Offer'



class UserUpdate(UserBase):
    username: Annotated[Optional[str] , Field(min_length=2)] = None
    gmail: Optional[EmailStr] = None
    age: Annotated[Optional[int] , Field(gt=2,lt=100)]= None
    gender: Optional[Literal['M','F']] = None


class JobBase(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    position : Annotated[str, Field(..., min_length=2)]
    industry: Annotated[str, Field(..., min_length=2)]
    location: Optional[str]
    date_applied: datetime.date 
    salary: Annotated[float, Field(gt=0) ]
    status: Literal['Pending', 'Interview','Ghosted', 'Offer']
    
    company: Annotated[str, Field(..., min_length=2)]


    
    
    

class JobCreate(JobBase):
   pass

class Job(JobBase):
    id: int 
    user_id: int
    user: UserPublicResponse



class JobUpdate(BaseModel):
    position : Annotated[ Optional[str], Field(..., min_length=2)] = None
    company: Annotated[ Optional[str], Field(..., min_length=2)] = None
    industry: Annotated[ Optional[str], Field(..., min_length=2)]  = None
    location: Annotated[ Optional[str], Field(..., min_length=2)]  = None
    date_applied: Optional[datetime.date]   = None
    salary: Annotated[Optional[float], Field(gt=0) ]  = None
    status: Optional[Literal['Pending', 'Interview','Ghosted', 'Offer']] = None
    user_id: Optional[float]  = None


class Token(BaseModel):
    access_token: str
    token_type: str

class Token_data(Token):
    username: str


