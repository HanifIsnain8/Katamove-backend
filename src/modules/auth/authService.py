from fastapi import HTTPException
from src.modules.auth .authRepository import authRepository
from src.utils.mail import sendVerificationEmail
from src.utils.otp import generateOtp, otpExpiry
from src.utils.password import hashPassword, verifyPassword
from datetime import datetime
from src.utils.jwt import createAccessToken, createRefreshToken, verifyAccessToken

class authService:

    async def register(data):
        try:
            existing_user = await authRepository.getUserByEmail(data.email)
            if existing_user:
                raise HTTPException(status_code=400, detail="Email already registered.")
            
            hashedPassword = hashPassword(data.password)
            otp = generateOtp()
            expired = otpExpiry()

            user = await authRepository.createUser(data.name, data.email, hashedPassword, otp, expired)
            
            sendVerificationEmail(data.email, otp)
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))
    
    async def login(data):
        try :
            user = await authRepository.getUserByEmail(data.email)
            if not user:
                raise HTTPException(status_code=404, detail="User not found.")
            
            if not verifyPassword(data.password, user.password):
                raise HTTPException(status_code=400, detail="Invalid password.")
            
            if not user.isVerified:
                raise HTTPException(status_code=400, detail="Email not verified.")
            
            accessToken = createAccessToken({"userId": user.userId, "role": user.role})
            refreshToken = createRefreshToken({"userId": user.userId, "role": user.role})
            await authRepository.saveRefreshToken(user.userId, refreshToken)
            
            return {"user": user, "accessToken": accessToken, "refreshToken": refreshToken}
        except Exception as e:
                raise HTTPException(status_code=400, detail=str(e))

    async def verifyEmail(data):
        try:
            user = await authRepository.getUserByEmail(data.email)
            if not user:
                raise HTTPException(status_code=404, detail="User not found.")
            
            if user.otp != data.otp:
                raise HTTPException(status_code=400, detail="Invalid OTP.")
            
            if user.otpExpired < datetime.utcnow():
                raise HTTPException(status_code=400, detail="OTP expired.")
            
            await authRepository.verifyUserEmail(data.email)
        except Exception as e:
                raise HTTPException(status_code=400, detail=str(e))
        
    async def resendVerificationEmail(data):
        try:
            user = await authRepository.getUserByEmail(data.email)
            if not user:
                raise HTTPException(status_code=404, detail="User not found.")
            
            if user.isVerified:
                raise HTTPException(status_code=400, detail="Email already verified.")
            
            otp = generateOtp()
            expired = otpExpiry()

            await authRepository.updateUserOtp(data.email, otp, expired)
            sendVerificationEmail(data.email, otp)
        except Exception as e:
                raise HTTPException(status_code=400, detail=str(e))

    async def refreshToken(data):
        try:
            refreshToken = verifyAccessToken(data.refreshToken)
            savedToken = await authRepository.getRefreshToken(data.refreshToken)
            if not savedToken:
                raise HTTPException(status_code=404, detail="Invalid refresh token.")
            
            accessToken = createAccessToken({"userId": refreshToken["userId"], "role": refreshToken["role"]})
            return accessToken
        except Exception as e:
                raise HTTPException(status_code=400, detail=str(e))
        
    async def logout(data):
        try:
            await authRepository.deleteRefreshToken(data.refreshToken)
        except Exception as e:
                raise HTTPException(status_code=400, detail=str(e))