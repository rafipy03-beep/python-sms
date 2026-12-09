from pydantic import BaseModel
from typing import Optional
class StudentCreate(BaseModel):
    name :      str
    roll :      str
    session :   str
    email:      str
    phone :     str
    address:    str
    department:str

class StudentResponse(StudentCreate):
    id : int

    class Config:
        from_attributes=True

class StudentUpdate(BaseModel):
    name:Optional[str]
    email:  Optional[str]=None
    phone :  Optional[str]=None
    address: Optional[str]=None
    department:Optional[str]=None