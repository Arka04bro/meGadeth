import numpy as np
from pathlib import Path
from PIL import Image

from app.cv.preprocessing import preprocess_image
from app.cv.mock_model import MockInterpreter
from app.cv.postprocessing import build_result, ARTIFACT_CLASSES


def test_preprocessing_output_shape(tmp_path):
    img = Image.new("RGB", (640, 480), color=(100, 150, 200))
    path = tmp_path / "test.jpg"
    img.save(path)

    result = preprocess_image(path)
    assert result.shape == (1, 224, 224, 3)
    assert result.dtype == np.float32
    assert 0.0 <= result.min() <= result.max() <= 1.0


def test_mock_model_output():
    mock = MockInterpreter()
    dummy_input = np.random.rand(1, 224, 224, 3).astype(np.float32)
    probs = mock.predict(dummy_input)

    assert probs.shape == (len(ARTIFACT_CLASSES),)
    assert abs(probs.sum() - 1.0) < 0.01


def test_postprocessing_confidence_levels():
    # High confidence
    probs_high = np.array([0.9, 0.02, 0.01, 0.01, 0.01, 0.01, 0.01, 0.02, 0.01], dtype=np.float32)
    result = build_result(probs_high)
    assert result.confidence_level == "high"
    assert result.top_category == "pottery"

    # Moderate confidence
    probs_mod = np.array([0.6, 0.1, 0.05, 0.05, 0.05, 0.05, 0.03, 0.04, 0.03], dtype=np.float32)
    result = build_result(probs_mod)
    assert result.confidence_level == "moderate"

    # Low confidence
    probs_low = np.array([0.2, 0.15, 0.12, 0.11, 0.1, 0.1, 0.08, 0.08, 0.06], dtype=np.float32)
    result = build_result(probs_low)
    assert result.confidence_level == "low"


def test_postprocessing_all_scores_sorted():
    probs = np.array([0.05, 0.3, 0.1, 0.05, 0.05, 0.15, 0.1, 0.1, 0.1], dtype=np.float32)
    result = build_result(probs)
    confidences = [s.confidence for s in result.all_scores]
    assert confidences == sorted(confidences, reverse=True)
