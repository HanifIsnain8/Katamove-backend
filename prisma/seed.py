from prisma import Prisma
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

db = Prisma()

def hash_password(password: str):
    return pwd_context.hash(password)

async def main():
    await db.connect()
    hashed_password = hash_password("12345678")
    await db.user.create(
        data={
            "name": "Hanif Isnain",
            "email": "hanifisnain8@gmail.com",
            "password": hashed_password,
            "role": "ADMIN",
            "isVerified": True
        }
    )
    await db.user.create(
        data={
            "name": "Muhammad Hanif Isnain",
            "email": "hanifisnain10@gmail.com",
            "password": hashed_password,
            "role": "USER",
            "isVerified": True
        }
    )

    print("✅ Seeding berhasil")

    await db.disconnect()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())