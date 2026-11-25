from src.modules.news.newsService import NewsService
from src.common.response import SuccessResponse
from src.modules.news.newsSchema import NewsData
from uuid import UUID
from fastapi import UploadFile

class NewsController:
    
    async def createNews(title: str, content: str, image: UploadFile):
        news = await NewsService.createNews(title, content, image)
        return SuccessResponse(
            message="News created successfully.",
            data=NewsData.model_validate(news))
    
    async def getAllNews():
        newsList = await NewsService.getAllNews()
        return SuccessResponse(
            message="News retrieved successfully.",
            data=[NewsData.model_validate(news) for news in newsList])
    
    async def getNewsById(newsId: UUID):
        news = await NewsService.getNewsById(newsId)
        return SuccessResponse(
            message="News retrieved successfully.",
            data=NewsData.model_validate(news))
    
    async def updateNews(newsId: UUID, title: str, content: str, image: UploadFile):
        updatedNews = await NewsService.updateNews(newsId, title, content, image)
        return SuccessResponse(
            message="News updated successfully.",
            data=NewsData.model_validate(updatedNews))
    
    async def deleteNews(newsId: UUID):
        await NewsService.deleteNews(newsId)
        return SuccessResponse(
            message="News deleted successfully.")