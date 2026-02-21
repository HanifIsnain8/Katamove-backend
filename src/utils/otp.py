import random
from datetime import datetime, timedelta

def generateOtp() -> str:
    return str(random.randint(100000, 999999))

def otpExpiry(minutes: int = 5):
    return datetime.utcnow() + timedelta(minutes=minutes)
