from fastapi import HTTPException
from src.common.response import SuccessResponse
from src.modules.auth.authService import authService
from src.modules.user.userSchema import userData
from src.modules.auth.authSchema import LoginResponse, RefreshTokenResponse


class authController:
    
    async def register(data):
        await authService.register(data)
        return SuccessResponse(
            message="Registration successful.")
    
    async def login(data):
        result = await authService.login(data)
        data = userData.model_validate(result["user"])
        return LoginResponse(
            status="success",
            message="Login successful.",
            data=data,
            accessToken=result["accessToken"],
            refreshToken=result["refreshToken"])

    async def verifyEmail(data):
        await authService.verifyEmail(data)
        return SuccessResponse(
            message="Email verification successful.")

    async def resendVerificationEmail(data):
        await authService.resendVerificationEmail(data)
        return SuccessResponse(
            message="Verification email sent successfully.")
    
    async def refreshToken(data):
        accessToken = await authService.refreshToken(data)
        return RefreshTokenResponse(
            status="success",
            message="Token refreshed successfully.",
            accessToken=accessToken)
    
    async def logout(data):
        await authService.logout(data)
        return SuccessResponse(
            message="Logout successful.")
