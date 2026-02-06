import json
import uuid
import csv
import io
from pathlib import Path

from fastapi import APIRouter, Request, Depends, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, StreamingResponse, RedirectResponse
from sqlalchemy.orm import Session

from app.models.database import get_db
from app.models.artifact import Artifact

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).parent.parent / "templates"))

ITEMS_PER_PAGE = 12


@router.get("/", response_class=HTMLResponse)
async def catalog_list(request: Request, page: int = 1, db: Session = Depends(get_db)):
    total = db.query(Artifact).count()
    total_pages = max(1, (total + ITEMS_PER_PAGE - 1) // ITEMS_PER_PAGE)
    page = max(1, min(page, total_pages))
    offset = (page - 1) * ITEMS_PER_PAGE

    artifacts = (
        db.query(Artifact)
        .order_by(Artifact.created_at.desc())
        .offset(offset)
        .limit(ITEMS_PER_PAGE)
        .all()
    )

    return templates.TemplateResponse("catalog.html", {
        "request": request,
        "artifacts": artifacts,
        "page": page,
        "total_pages": total_pages,
        "total": total,
    })


@router.get("/{artifact_id}", response_class=HTMLResponse)
async def artifact_detail(request: Request, artifact_id: int, db: Session = Depends(get_db)):
    artifact = db.query(Artifact).filter(Artifact.id == artifact_id).first()
    if not artifact:
        return templates.TemplateResponse("artifact_detail.html", {
            "request": request,
            "artifact": None,
        })

    scores = []
    if artifact.all_scores_json:
        try:
            scores = json.loads(artifact.all_scores_json)
        except json.JSONDecodeError:
            pass

    return templates.TemplateResponse("artifact_detail.html", {
        "request": request,
        "artifact": artifact,
        "scores": scores,
    })


@router.post("/save")
async def save_artifact(
    request: Request,
    primary_type: str = Form(...),
    confidence: float = Form(...),
    confidence_level: str = Form(...),
    all_scores_json: str = Form("[]"),
    image_path: str = Form(...),
    site_name: str = Form(""),
    location: str = Form(""),
    layer_context: str = Form(""),
    notes: str = Form(""),
    finder: str = Form(""),
    db: Session = Depends(get_db),
):
    artifact = Artifact(
        artifact_id=f"ART-{uuid.uuid4().hex[:8].upper()}",
        primary_type=primary_type,
        confidence=confidence,
        confidence_level=confidence_level,
        all_scores_json=all_scores_json,
        image_path=image_path,
        site_name=site_name or None,
        location=location or None,
        layer_context=layer_context or None,
        notes=notes or None,
        finder=finder or None,
    )
    db.add(artifact)
    db.commit()
    db.refresh(artifact)

    return RedirectResponse(url=f"/catalog/{artifact.id}", status_code=303)


@router.post("/{artifact_id}/delete")
async def delete_artifact(artifact_id: int, db: Session = Depends(get_db)):
    artifact = db.query(Artifact).filter(Artifact.id == artifact_id).first()
    if artifact:
        db.delete(artifact)
        db.commit()
    return RedirectResponse(url="/catalog", status_code=303)


@router.get("/export/csv")
async def export_csv(db: Session = Depends(get_db)):
    artifacts = db.query(Artifact).order_by(Artifact.created_at.desc()).all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "artifact_id", "primary_type", "confidence", "confidence_level",
        "site_name", "location", "layer_context", "notes", "finder", "created_at",
    ])
    for a in artifacts:
        writer.writerow([
            a.artifact_id, a.primary_type, a.confidence, a.confidence_level,
            a.site_name or "", a.location or "", a.layer_context or "",
            a.notes or "", a.finder or "",
            a.created_at.isoformat() if a.created_at else "",
        ])

    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=artifact_catalog.csv"},
    )


@router.get("/export/json")
async def export_json(db: Session = Depends(get_db)):
    artifacts = db.query(Artifact).order_by(Artifact.created_at.desc()).all()

    data = []
    for a in artifacts:
        data.append({
            "artifact_id": a.artifact_id,
            "primary_type": a.primary_type,
            "confidence": a.confidence,
            "confidence_level": a.confidence_level,
            "site_name": a.site_name,
            "location": a.location,
            "layer_context": a.layer_context,
            "notes": a.notes,
            "finder": a.finder,
            "created_at": a.created_at.isoformat() if a.created_at else None,
        })

    json_str = json.dumps(data, indent=2)
    return StreamingResponse(
        iter([json_str]),
        media_type="application/json",
        headers={"Content-Disposition": "attachment; filename=artifact_catalog.json"},
    )
