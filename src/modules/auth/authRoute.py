from fastapi import APIRouter
from src.common.response import SuccessResponse
from src.modules.auth.authSchema import LogoutRequest, RefreshTokenResponse, RegisterRequest,LoginRequest, LoginResponse, VerifyEmailRequest, ResendVerificationEmailRequest, RefreshTokenRequest
from src.modules.auth.authController import authController

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post(
    "/register",
    response_model=SuccessResponse[None],
    response_model_exclude_none=True,
    status_code=201
)
async def register(payload: RegisterRequest):
    return await authController.register(payload)

@router.post(
    "/login",
    response_model=LoginResponse,
    response_model_exclude_none=True,
    status_code=200
)
async def login(payload: LoginRequest):
    return await authController.login(payload)

@router.post(
    "/verify-email",
    response_model=SuccessResponse[None],
    response_model_exclude_none=True,
    status_code=200
)
async def verifyEmail(payload: VerifyEmailRequest):
    return await authController.verifyEmail(payload)

@router.post(
    "/resend-verification-email",
    response_model=SuccessResponse[None],
    response_model_exclude_none=True,
    status_code=200
)
async def resendVerificationEmail(payload: ResendVerificationEmailRequest):
    return await authController.resendVerificationEmail(payload)

@router.post(
    "/refresh-token",
    response_model=RefreshTokenResponse,
    response_model_exclude_none=True,
    status_code=200
)
async def refreshToken(payload: RefreshTokenRequest):
    return await authController.refreshToken(payload)

@router.post(
    "/logout",
    response_model=SuccessResponse[None],
    response_model_exclude_none=True,
    status_code=200
)
async def logout(payload: LogoutRequest):
    return await authController.logout(payload)
    