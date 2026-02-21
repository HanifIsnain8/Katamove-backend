from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from src.utils.jwt import verifyAccessToken
from src.modules.auth.authRepository import authRepository

security = HTTPBearer()

async def getCurrentUser(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = verifyAccessToken(token)

    userId = payload.get("userId")

    user = await authRepository.findUserById(userId)
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    return user

async def requireAdmin(currentUser = Depends(getCurrentUser)):
    if currentUser.role != "ADMIN":
        raise HTTPException(status_code=403, detail="You do not have permission to access this resource.")
    return currentUser

