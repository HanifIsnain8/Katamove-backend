from pydantic import BaseModel, field_validator
from enum import Enum

DEFAULT_PHOTO = "https://res.cloudinary.com/dzjltvftq/image/upload/v1749689234/user-front-side-with-white-background_svbkoc.jpg"

class Role(str, Enum):
    USER = "USER"
    ADMIN = "ADMIN"

class Belt(str, Enum):
    WHITE = "WHITE"
    YELLOW = "YELLOW"
    ORANGE = "ORANGE"
    GREEN = "GREEN"
    BLUE = "BLUE"
    BROWN = "BROWN"
    BLACK = "BLACK"

class userData(BaseModel):
    userId: str
    name: str
    email: str
    role: Role
    photoUrl: str | None = None
    belt: Belt 

    @field_validator("photoUrl", mode="before")
    @classmethod
    def set_default_photo(cls, v):
        return v or DEFAULT_PHOTO

    class Config:
        from_attributes = True