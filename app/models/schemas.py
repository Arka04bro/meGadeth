from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class CategoryScore(BaseModel):
    category: str
    confidence: float
    display_name: str


class ClassificationResult(BaseModel):
    top_category: str
    top_confidence: float
    confidence_level: str
    all_scores: List[CategoryScore]
    analysis: str


class ArtifactCreate(BaseModel):
    primary_type: str
    confidence: float
    confidence_level: str
    all_scores_json: str
    image_path: str
    site_name: Optional[str] = None
    location: Optional[str] = None
    layer_context: Optional[str] = None
    notes: Optional[str] = None
    finder: Optional[str] = None


class ArtifactResponse(BaseModel):
    id: int
    artifact_id: str
    primary_type: str
    confidence: float
    confidence_level: str
    site_name: Optional[str]
    location: Optional[str]
    image_path: str
    notes: Optional[str]
    created_at: datetime

    model_config = {"from_attributes": True}
