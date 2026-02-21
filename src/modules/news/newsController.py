from src.modules.news.newsService import newsService
from src.common.response import SuccessResponse
from src.modules.news.newsSchema import NewsData
from uuid import UUID
from fastapi import UploadFile

class newsController:
    
    async def createNews(title: str, content: str, image: UploadFile):
        news = await newsService.createNews(title, content, image)
        return SuccessResponse(
            message="News created successfully.",
            data=NewsData.model_validate(news))
    
    async def getAllNews():
        newsList = await newsService.getAllNews()
        return SuccessResponse(
            message="News retrieved successfully.",
            data=[NewsData.model_validate(news) for news in newsList])
    
    async def getNewsById(newsId: UUID):
        news = await newsService.getNewsById(newsId)
        return SuccessResponse(
            message="News retrieved successfully.",
            data=NewsData.model_validate(news))
    
    async def updateNews(newsId: UUID, title: str, content: str, image: UploadFile):
        updatedNews = await newsService.updateNews(newsId, title, content, image)
        return SuccessResponse(
            message="News updated successfully.",
            data=NewsData.model_validate(updatedNews))
    
    async def deleteNews(newsId: UUID):
        await newsService.deleteNews(newsId)
        return SuccessResponse(
            message="News deleted successfully.")