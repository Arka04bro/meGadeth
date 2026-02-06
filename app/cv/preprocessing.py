import numpy as np
from PIL import Image
from pathlib import Path
from app.config import settings


def preprocess_image(image_path: Path) -> np.ndarray:
    """Load image, resize to model input size, prepare for inference.

    MobileNetV3 from Keras (with include_preprocessing=True) expects
    pixel values in [0, 255] range -- internal rescaling to [-1, 1]
    is baked into the model.

    For mock model or custom-trained models, [0, 1] normalization
    is applied instead.

    Returns: np.ndarray of shape (1, INPUT_SIZE, INPUT_SIZE, 3), dtype float32.
    """
    img = Image.open(image_path).convert("RGB")
    img = img.resize((settings.INPUT_SIZE, settings.INPUT_SIZE), Image.LANCZOS)
    arr = np.array(img, dtype=np.float32)

    if settings.USE_MOCK_MODEL:
        arr = arr / 255.0
    # For real TFLite model: keep [0, 255] range
    # MobileNetV3 with include_preprocessing=True handles normalization internally

    arr = np.expand_dims(arr, axis=0)
    return arr
