from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

from app.config import settings
from app.models.database import create_tables
from app.cv.inference import ModelManager
from app.routers import identify, beginner, methodology, catalog, camera


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    Path(settings.BASE_DIR / "data").mkdir(parents=True, exist_ok=True)
    create_tables()
    app.state.model_manager = ModelManager(settings.get_model_path())
    app.state.model_manager.load()
    yield
    # Shutdown
    app.state.model_manager.unload()


app = FastAPI(
    title="Archaeological Field Assistant",
    description="Artifact identification and archaeological reference tool",
    version="1.0.0",
    lifespan=lifespan,
)

app.mount("/static", StaticFiles(directory=str(Path(__file__).parent / "static")), name="static")
app.mount("/uploads", StaticFiles(directory=str(settings.UPLOAD_DIR)), name="uploads")

templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))

app.include_router(identify.router, prefix="/identify", tags=["identification"])
app.include_router(beginner.router, prefix="/beginner", tags=["beginner"])
app.include_router(methodology.router, prefix="/methodology", tags=["methodology"])
app.include_router(catalog.router, prefix="/catalog", tags=["catalog"])
app.include_router(camera.router, prefix="/camera", tags=["camera"])


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "camera_enabled": settings.ENABLE_CAMERA,
    })
