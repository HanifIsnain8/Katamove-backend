from src.config.database import db
from datetime import datetime
from uuid import UUID

class NewsRepository:
    
    async def createNews(data):
        news = await db.news.create(
            data=data
        )
        return news
    
    async def getAllNews():
        return await db.news.find_many(
            where={"deletedAt": None},
            order={"createdAt": "desc"}
        )
    
    async def getNewsById(newsId: UUID):
        return await db.news.find_unique(
            where={
                "newsId": str(newsId),
                "deletedAt": None
            }
        )
    
    async def updateNews(newsId: UUID, data):
        return await db.news.update(
            where={"newsId": str(newsId)},
            data=data
        )
    
    async def deleteNews(newsId: UUID):
        await db.news.update(
            where={"newsId": str(newsId)},
            data={"deletedAt": datetime.utcnow()}
        )