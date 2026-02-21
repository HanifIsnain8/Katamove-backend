from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class CreateNews(BaseModel):
    title: str
    content: str
    imageUrl: Optional[str] = None

class UpdateNews(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    imageUrl: Optional[str] = None

class NewsData(BaseModel):
    newsId: UUID
    title: str
    content: str
    imageUrl: Optional[str] = None
    createdAt: datetime
    updatedAt: datetime

    class Config:
        from_attributes = True
