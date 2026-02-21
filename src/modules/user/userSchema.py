from pydantic import BaseModel
from enum import Enum

class Role(str, Enum):
    USER = "USER"
    ADMIN = "ADMIN"

class userData(BaseModel):
    userId: str
    name: str
    email: str
    role: Role

    class Config:
        from_attributes = True