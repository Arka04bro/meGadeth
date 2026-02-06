from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    APP_NAME: str = "Archaeological Field Assistant"
    DEBUG: bool = False

    # Paths
    BASE_DIR: Path = Path(__file__).resolve().parent.parent
    UPLOAD_DIR: Path = Path(__file__).resolve().parent.parent / "uploads"
    DATABASE_URL: str = ""

    # Model settings
    INPUT_SIZE: int = 224
    CONFIDENCE_THRESHOLD: float = 0.3
    NUM_THREADS: int = 4
    USE_MOCK_MODEL: bool = True

    # Camera
    ENABLE_CAMERA: bool = False
    CAMERA_RESOLUTION_W: int = 1280
    CAMERA_RESOLUTION_H: int = 720

    # Limits
    MAX_UPLOAD_SIZE_MB: int = 10

    model_config = {"env_file": ".env", "extra": "ignore"}

    def get_model_path(self) -> Path:
        return self.BASE_DIR / "ml" / "models" / "artifact_classifier.tflite"

    def get_labels_path(self) -> Path:
        return self.BASE_DIR / "ml" / "models" / "labels.txt"

    def get_database_url(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL
        db_path = self.BASE_DIR / "data" / "artifacts.db"
        return f"sqlite:///{db_path}"


settings = Settings()
