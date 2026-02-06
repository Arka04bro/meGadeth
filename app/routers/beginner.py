import json
import uuid
import shutil
from pathlib import Path

from fastapi import APIRouter, Request, UploadFile, File
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

from app.config import settings
from app.cv.pipeline import ClassificationPipeline

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).parent.parent / "templates"))

# Load educational context at module level
_edu_path = Path(__file__).parent.parent / "data" / "educational_context.json"
with open(_edu_path, "r", encoding="utf-8") as f:
    EDUCATIONAL_CONTEXT = json.load(f)


def get_confidence_text(confidence: float) -> str:
    if confidence >= 0.8:
        return "I'm quite confident"
    elif confidence >= 0.6:
        return "I think"
    elif confidence >= 0.4:
        return "This might be"
    else:
        return "I'm not sure, but this could be"


@router.get("/", response_class=HTMLResponse)
async def beginner_page(request: Request):
    return templates.TemplateResponse("beginner.html", {
        "request": request,
        "result": None,
    })


@router.post("/", response_class=HTMLResponse)
async def beginner_identify(
    request: Request,
    image: UploadFile = File(...),
):
    file_id = str(uuid.uuid4())
    ext = Path(image.filename).suffix or ".jpg"
    save_path = settings.UPLOAD_DIR / f"{file_id}{ext}"

    with open(save_path, "wb") as f:
        shutil.copyfileobj(image.file, f)

    pipeline = ClassificationPipeline(request.app.state.model_manager)
    result = await pipeline.classify(save_path)

    edu = EDUCATIONAL_CONTEXT.get(result.top_category, {})
    confidence_text = get_confidence_text(result.top_confidence)

    return templates.TemplateResponse("beginner.html", {
        "request": request,
        "result": result,
        "edu": edu,
        "confidence_text": confidence_text,
        "image_url": f"/uploads/{file_id}{ext}",
    })
