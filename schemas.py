from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    name : str
    surname : str
    email : str
    password : str


class UserUpdate(BaseModel):
    name : Optional[str] = None
    surname : Optional[str] = None
    email : Optional[str] = None
    password : Optional[str] = None


class LogIn(BaseModel):
    email : str 
    password : str 