import uuid
from pathlib import Path
from app.config import settings

try:
    from picamera2 import Picamera2
    PICAMERA_AVAILABLE = True
except ImportError:
    PICAMERA_AVAILABLE = False


async def capture_frame() -> Path:
    """Capture a single frame from the Raspberry Pi camera."""
    if not PICAMERA_AVAILABLE:
        raise RuntimeError("picamera2 is not available on this system.")

    picam = Picamera2()
    config = picam.create_still_configuration(
        main={"size": (settings.CAMERA_RESOLUTION_W, settings.CAMERA_RESOLUTION_H)}
    )
    picam.configure(config)
    picam.start()

    file_id = str(uuid.uuid4())
    save_path = settings.UPLOAD_DIR / f"{file_id}.jpg"
    picam.capture_file(str(save_path))
    picam.stop()
    picam.close()

    return save_path
