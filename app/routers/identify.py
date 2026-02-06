import json
import uuid
import shutil
from pathlib import Path

from fastapi import APIRouter, Request, UploadFile, File, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

from app.config import settings
from app.cv.pipeline import ClassificationPipeline

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).parent.parent / "templates"))


@router.get("/", response_class=HTMLResponse)
async def identify_page(request: Request):
    return templates.TemplateResponse("identify.html", {
        "request": request,
        "result": None,
    })


@router.post("/", response_class=HTMLResponse)
async def identify_artifact(
    request: Request,
    image: UploadFile = File(...),
    location: str = Form(""),
    notes: str = Form(""),
):
    file_id = str(uuid.uuid4())
    ext = Path(image.filename).suffix or ".jpg"
    save_path = settings.UPLOAD_DIR / f"{file_id}{ext}"

    with open(save_path, "wb") as f:
        shutil.copyfileobj(image.file, f)

    pipeline = ClassificationPipeline(request.app.state.model_manager)
    result = await pipeline.classify(save_path)

    all_scores_json = json.dumps([s.model_dump() for s in result.all_scores])

    return templates.TemplateResponse("identify.html", {
        "request": request,
        "result": result,
        "all_scores_json": all_scores_json,
        "image_url": f"/uploads/{file_id}{ext}",
        "location": location,
        "notes": notes,
        "file_id": file_id,
    })


@router.post("/api")
async def identify_artifact_api(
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
    return result.model_dump()
