import csv
import json
import io
from typing import List
from app.models.artifact import Artifact


def artifacts_to_csv(artifacts: List[Artifact]) -> str:
    """Export artifact list as CSV string."""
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
    return output.getvalue()


def artifacts_to_json(artifacts: List[Artifact]) -> str:
    """Export artifact list as JSON string."""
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
    return json.dumps(data, indent=2)
