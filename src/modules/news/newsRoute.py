from fastapi import APIRouter, UploadFile, File, Form
from src.modules.news.newsController import newsController
from src.modules.news.newsSchema import CreateNews, UpdateNews, NewsData
from src.common.response import SuccessResponse
from typing import List
from uuid import UUID
from fastapi import Depends
from src.dependencies.authDependency import getCurrentUser, requireAdmin

router = APIRouter(prefix="/api/news", tags=["News"])

@router.post(
    "",
    response_model=SuccessResponse[NewsData],
    response_model_exclude_none=True,
    status_code=201,
    dependencies=[Depends(requireAdmin)]
)
async def createNews(
    title: str = Form(...),
    content: str = Form(...),
    image: UploadFile = File(None),
):
    return await newsController.createNews(title, content, image)

@router.get(
    "",
    response_model=SuccessResponse[List[NewsData]],
    response_model_exclude_none=True,
    status_code=200
)
async def getAllNews():
    return await newsController.getAllNews()

@router.get(
    "/{newsId}",
    response_model=SuccessResponse[NewsData],
    response_model_exclude_none=True,    
    status_code=200
)
async def getNewsById(newsId: UUID):
    return await newsController.getNewsById(newsId)

@router.put(
    "/{newsId}",
    response_model=SuccessResponse[NewsData],
    response_model_exclude_none=True,    
    status_code=200,
    dependencies=[Depends(requireAdmin)]
)
async def updateNews(
    newsId: UUID,
    title: str = Form(None),
    content: str = Form(None),
    image: UploadFile = File(None)
):
    return await newsController.updateNews(newsId, title, content, image)

@router.delete(
    "/{newsId}",
    response_model=SuccessResponse[None],
    response_model_exclude_none=True,    
    status_code=200,
    dependencies=[Depends(requireAdmin)]
)
async def deleteNews(newsId: UUID):
    return await newsController.deleteNews(newsId)