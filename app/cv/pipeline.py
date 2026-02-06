from pathlib import Path
from app.cv.preprocessing import preprocess_image
from app.cv.inference import ModelManager
from app.cv.postprocessing import build_result
from app.models.schemas import ClassificationResult
from app.config import settings


class ClassificationPipeline:
    def __init__(self, model_manager: ModelManager):
        self.model_manager = model_manager

    async def classify(self, image_path: Path) -> ClassificationResult:
        input_data = preprocess_image(image_path)
        probabilities = self.model_manager.predict(input_data)
        result = build_result(probabilities, threshold=settings.CONFIDENCE_THRESHOLD)
        return result
