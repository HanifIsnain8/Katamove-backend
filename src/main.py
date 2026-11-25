from fastapi import FastAPI, HTTPException, APIRouter
from fastapi.exceptions import RequestValidationError
from src.common.exceptionHandler import httpExceptionHandler, validationExceptionHandler
from src.config.database import db
from src.modules.auth import authRoute
from src.modules.news import newsRoute

app = FastAPI()

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()


app.add_exception_handler(HTTPException, httpExceptionHandler)
app.add_exception_handler(RequestValidationError, validationExceptionHandler)


@app.get("/")
async def root():
    return {"message": "Hello World"}

api = APIRouter(prefix="/api")
api.include_router(authRoute.router)
api.include_router(newsRoute.router)
app.include_router(api)