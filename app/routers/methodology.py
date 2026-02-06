import json
from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).parent.parent / "templates"))

# Load methodology content at module level
_meth_path = Path(__file__).parent.parent / "data" / "methodology.json"
with open(_meth_path, "r", encoding="utf-8") as f:
    METHODOLOGY_DATA = json.load(f)


@router.get("/", response_class=HTMLResponse)
async def methodology_page(request: Request):
    return templates.TemplateResponse("methodology.html", {
        "request": request,
        "sections": METHODOLOGY_DATA["sections"],
    })
