import cloudinary.uploader
from src.config.settings import settings

ALLOWED_IMAGE_TYPES = ["image/jpeg", "image/png"]
MAX_IMAGE_SIZE = 2 * 1024 * 1024 

async def uploadImage(file):

    if file.content_type not in ALLOWED_IMAGE_TYPES:
        raise ValueError("Unsupported file type. Only JPEG and PNG are allowed.")

    if file.size > MAX_IMAGE_SIZE:
        raise ValueError("File size exceeds the maximum limit of 2MB.")
    
    await file.seek(0)
    
    filename = file.filename.rsplit(".", 1)[0]
    
    result = cloudinary.uploader.upload(
        file.file,
        public_id=filename,
        folder=settings.CLOUDINARY_FOLDER,
    )

    return {
        "url": result["secure_url"],
        "public_id": result["public_id"]
    }