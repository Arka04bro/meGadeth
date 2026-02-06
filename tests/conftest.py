import os
import pytest
from pathlib import Path

# Force mock model before any app imports
os.environ["USE_MOCK_MODEL"] = "true"
os.environ["ENABLE_CAMERA"] = "false"

from fastapi.testclient import TestClient
from PIL import Image

from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture
def sample_image(tmp_path):
    """Create a minimal test JPEG image."""
    img = Image.new("RGB", (224, 224), color=(128, 64, 32))
    path = tmp_path / "test_artifact.jpg"
    img.save(path, "JPEG")
    return path
