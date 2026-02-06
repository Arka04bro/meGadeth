from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime, timezone
from app.models.database import Base


class Artifact(Base):
    __tablename__ = "artifacts"

    id = Column(Integer, primary_key=True, index=True)
    artifact_id = Column(String(50), unique=True, index=True)

    # Classification
    primary_type = Column(String(50), nullable=False)
    confidence = Column(Float)
    confidence_level = Column(String(20))
    all_scores_json = Column(Text)

    # Provenance
    site_name = Column(String(200))
    location = Column(String(200))
    layer_context = Column(String(200))
    depth = Column(String(50))

    # Documentation
    image_path = Column(String(500))
    thumbnail_path = Column(String(500))
    notes = Column(Text)
    finder = Column(String(100))

    # Metadata
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, onupdate=lambda: datetime.now(timezone.utc))
