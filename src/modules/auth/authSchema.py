from pydantic import BaseModel, EmailStr
from src.modules.user.userSchema import userData


class RegisterRequest(BaseModel):
    name: str
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    status: str
    message: str
    data: userData
    accessToken: str
    refreshToken: str

class VerifyEmailRequest(BaseModel):
    email: EmailStr
    otp: str

class ResendVerificationEmailRequest(BaseModel):
    email: EmailStr

class RefreshTokenRequest(BaseModel):
    refreshToken: str

class RefreshTokenResponse(BaseModel):
    status: str
    message: str
    accessToken: str

class LogoutRequest(BaseModel):
    refreshToken: str