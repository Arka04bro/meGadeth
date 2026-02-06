from pathlib import Path
from PIL import Image
from app.config import settings


def validate_image(file_path: Path) -> bool:
    """Check that the file is a valid image."""
    try:
        with Image.open(file_path) as img:
            img.verify()
        return True
    except Exception:
        return False


def create_thumbnail(image_path: Path, max_size: int = 300) -> Path:
    """Create a thumbnail version of the image."""
    thumb_name = f"thumb_{image_path.name}"
    thumb_path = image_path.parent / thumb_name

    with Image.open(image_path) as img:
        img.thumbnail((max_size, max_size), Image.LANCZOS)
        img.save(thumb_path, quality=85)

    return thumb_path
