from fastapi import HTTPException, UploadFile
from src.modules.news.newsRepository import NewsRepository
from uuid import UUID
from src.utils.upload import uploadImage

class NewsService:

    async def createNews(title: str, content: str, image: UploadFile):
        try:
            imageUrl = None
            if image:
                uploadResult = await uploadImage(image)
                imageUrl = uploadResult["url"]

            data = {
                "title": title,
                "content": content,
                "imageUrl": imageUrl
            }
            
            news = await NewsRepository.createNews(data)
            return news
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))
    
    async def getAllNews():
        try:
            newsList = await NewsRepository.getAllNews()
            return newsList
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))
    
    async def getNewsById(newsId: UUID):
        try:
            news = await NewsRepository.getNewsById(newsId)
            if not news:
                raise HTTPException(status_code=404, detail="News not found.")
            return news
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))
    
    async def updateNews(newsId: UUID, title: str, content: str, image: UploadFile):
        try:
            existingNews = await NewsRepository.getNewsById(newsId)
            if not existingNews:
                raise HTTPException(status_code=404, detail="News not found.")
            
            updatedData = {}

            if title:
                updatedData["title"] = title

            if content:
                updatedData["content"] = content

            if image:
                uploadResult = await uploadImage(image)
                updatedData["imageUrl"] = uploadResult["url"]
            
            updatedNews = await NewsRepository.updateNews(newsId, updatedData)
            return updatedNews
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))
    
    async def deleteNews(newsId: UUID):
        try:
            existingNews = await NewsRepository.getNewsById(newsId)
            if not existingNews:
                raise HTTPException(status_code=404, detail="News not found.")
            
            await NewsRepository.deleteNews(newsId)
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))