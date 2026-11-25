from src.config.database import db

class AuthRepository:
    
    async def getUserByEmail(email: str):
        return await db.user.find_unique(where={"email": email})
    
    async def getUserById(userId: int):
        return await db.user.find_unique(where={"userId": userId})
    
    async def createUser(name: str, email: str, password: str, otp: str, otpExpired):
        return await db.user.create(
            data={
                "name": name,
                "email": email,
                "password": password,
                "otp": otp, 
                "otpExpired": otpExpired
            }
        )
    
    async def verifyUserEmail(email: str):
        await db.user.update(
            where={"email": email},
            data={"isVerified": True, "otp": None, "otpExpired": None}
        )

    async def updateUserOtp(email: str, otp: str, otpExpired):
        await db.user.update(
            where={"email": email},
            data={"otp": otp, "otpExpired": otpExpired}
        )

    async def saveRefreshToken(userId: int, refreshToken: str):
        await db.user.update(
            where={"userId": userId},
            data={"refreshToken": refreshToken}
        )

    async def getRefreshToken(refreshToken: str):
        return await db.user.find_first(where={"refreshToken": refreshToken})
    
    async def deleteRefreshToken(token: str):
        await db.user.update(
            where={"refreshToken": token},
            data={"refreshToken": None}
        )