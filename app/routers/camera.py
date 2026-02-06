import json
import uuid
import base64
from pathlib import Path

from fastapi import APIRouter, Request, UploadFile, File
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse

from app.config import settings
from app.cv.pipeline import ClassificationPipeline

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).parent.parent / "templates"))


@router.get("/", response_class=HTMLResponse)
async def camera_page(request: Request):
    return templates.TemplateResponse("camera.html", {
        "request": request,
        "camera_available": settings.ENABLE_CAMERA,
        "result": None,
    })


@router.post("/capture", response_class=HTMLResponse)
async def capture_and_classify(request: Request):
    """Capture from Raspberry Pi picamera2 (server-side camera)."""
    if not settings.ENABLE_CAMERA:
        return templates.TemplateResponse("camera.html", {
            "request": request,
            "camera_available": False,
            "result": None,
            "error": "Pi camera is not enabled. Use the webcam below or set ENABLE_CAMERA=true on a Raspberry Pi.",
        })

    from app.cv.camera_capture import capture_frame

    try:
        image_path = await capture_frame()
    except RuntimeError as e:
        return templates.TemplateResponse("camera.html", {
            "request": request,
            "camera_available": True,
            "result": None,
            "error": str(e),
        })

    pipeline = ClassificationPipeline(request.app.state.model_manager)
    result = await pipeline.classify(image_path)

    return templates.TemplateResponse("camera.html", {
        "request": request,
        "camera_available": True,
        "result": result,
        "image_url": f"/uploads/{image_path.name}",
    })


@router.post("/webcam")
async def webcam_classify(request: Request):
    """Classify a frame captured from browser webcam (base64 JPEG)."""
    body = await request.json()
    image_data = body.get("image", "")

    # Strip data URL prefix if present
    if "," in image_data:
        image_data = image_data.split(",", 1)[1]

    img_bytes = base64.b64decode(image_data)

    file_id = str(uuid.uuid4())
    save_path = settings.UPLOAD_DIR / f"{file_id}.jpg"
    with open(save_path, "wb") as f:
        f.write(img_bytes)

    pipeline = ClassificationPipeline(request.app.state.model_manager)
    result = await pipeline.classify(save_path)

    return JSONResponse({
        "top_category": result.top_category,
        "top_confidence": result.top_confidence,
        "confidence_level": result.confidence_level,
        "all_scores": [s.model_dump() for s in result.all_scores],
        "analysis": result.analysis,
        "image_url": f"/uploads/{file_id}.jpg",
    })
