import numpy as np
from app.models.schemas import ClassificationResult, CategoryScore

ARTIFACT_CLASSES = [
    "pottery", "tools", "bones", "coins", "textiles",
    "metal", "stone", "glass", "organic",
]

ANALYSIS_TEMPLATES = {
    "pottery": (
        "This appears to be a ceramic or pottery fragment. Key diagnostic features to "
        "examine include the fabric color and texture, temper inclusions, surface treatment "
        "(slip, glaze, burnish), rim or base profile, and any decorative elements. "
        "Pottery is one of the most common archaeological finds and can provide important "
        "chronological and cultural information."
    ),
    "tools": (
        "This object shows characteristics consistent with a tool or implement. Look for "
        "evidence of deliberate shaping, use-wear patterns, hafting marks, or edge "
        "modification. Tools can be made from stone (lithics), bone, antler, metal, or "
        "wood, and their form often indicates their function."
    ),
    "bones": (
        "This appears to be a bone or skeletal fragment. Important features include the "
        "bone's density, cortical thickness, surface condition, and any evidence of "
        "butchery marks, burning, or pathology. Faunal remains provide valuable data "
        "about diet, economy, and environment."
    ),
    "coins": (
        "This object resembles a coin or monetary item. Look for inscriptions, portraits, "
        "symbols, denomination marks, and mint marks. Coins are excellent dating tools in "
        "archaeology and provide information about trade networks and political authority."
    ),
    "textiles": (
        "This appears to be a textile or fiber-based material. Examine the weave structure, "
        "fiber type, thread count, and any dye residues or decorative patterns. Textiles "
        "rarely survive in the archaeological record except in very dry, very wet, or "
        "anaerobic conditions, making any find significant."
    ),
    "metal": (
        "This appears to be a metallic artifact. Key features to note include the metal "
        "type (iron, copper alloy, silver, gold), corrosion products, manufacturing "
        "technique (cast, hammered, drawn), and any decoration or inscriptions. The metal "
        "type and technique can help with dating and cultural attribution."
    ),
    "stone": (
        "This appears to be a worked or modified stone object. Look for flaking scars, "
        "grinding surfaces, polish, pecking marks, or deliberate shaping. Stone artifacts "
        "range from simple flaked tools to elaborate ground and polished items. The raw "
        "material type can indicate trade or procurement patterns."
    ),
    "glass": (
        "This appears to be a glass fragment or object. Examine the color, transparency, "
        "thickness, bubble content, and any surface decoration (trailing, mold-blowing, "
        "cutting). Glass production techniques changed significantly over time, making "
        "glass a useful chronological indicator."
    ),
    "organic": (
        "This appears to be an organic material artifact, possibly wood, leather, shell, "
        "or plant-based material. Organic materials require special conservation attention "
        "as they are highly susceptible to deterioration once removed from their burial "
        "environment. Keep the item in conditions similar to where it was found."
    ),
}


def build_result(probabilities: np.ndarray, threshold: float = 0.3) -> ClassificationResult:
    """Convert raw model probabilities into a structured classification result."""
    scores = []
    for i, cls in enumerate(ARTIFACT_CLASSES):
        scores.append(CategoryScore(
            category=cls,
            confidence=round(float(probabilities[i]), 4),
            display_name=cls.title(),
        ))

    scores.sort(key=lambda x: x.confidence, reverse=True)
    top = scores[0]

    if top.confidence >= 0.8:
        confidence_level = "high"
    elif top.confidence >= 0.5:
        confidence_level = "moderate"
    else:
        confidence_level = "low"

    analysis = ANALYSIS_TEMPLATES.get(top.category, "Further examination recommended.")

    return ClassificationResult(
        top_category=top.category,
        top_confidence=top.confidence,
        confidence_level=confidence_level,
        all_scores=scores,
        analysis=analysis,
    )
