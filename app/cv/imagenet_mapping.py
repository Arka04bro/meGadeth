"""Mapping of ImageNet 1000 classes to 9 archaeological artifact categories.

Each ImageNet class index maps to (archaeological_category, weight).
Weight indicates how strongly this ImageNet class correlates with the category.
Classes not listed get distributed as a small baseline across all categories.
"""

# ImageNet class index → (archaeological_category, weight)
# Based on ImageNet class list from keras.applications

IMAGENET_TO_ARTIFACT = {
    # === POTTERY / CERAMICS ===
    # Vessels, containers, ceramic-like objects
    618: ("pottery", 1.0),   # jug (large)
    653: ("pottery", 0.9),   # measuring cup (ceramic-like)
    737: ("pottery", 1.0),   # pot, flowerpot
    738: ("pottery", 1.0),   # potter's wheel
    739: ("pottery", 0.6),   # power drill (not pottery but cylindrical)
    809: ("pottery", 0.8),   # soup bowl
    849: ("pottery", 0.9),   # teapot
    883: ("pottery", 1.0),   # vase
    968: ("pottery", 0.9),   # cup
    504: ("pottery", 0.8),   # coffee mug
    505: ("pottery", 0.5),   # coffeepot
    567: ("pottery", 0.7),   # fountain
    659: ("pottery", 0.7),   # mixing bowl
    756: ("pottery", 0.6),   # rain barrel
    797: ("pottery", 0.5),   # sleeping bag (rolled, cylindrical)
    907: ("pottery", 0.8),   # water jug
    910: ("pottery", 0.7),   # water bottle
    572: ("pottery", 0.5),   # goblet
    975: ("pottery", 0.5),   # lakeside (context)
    550: ("pottery", 0.6),   # espresso maker

    # === TOOLS / IMPLEMENTS ===
    # Blades, hammers, implements
    499: ("tools", 0.9),     # cleaver
    587: ("tools", 1.0),     # hammer
    689: ("tools", 0.8),     # ax / hatchet
    727: ("tools", 0.9),     # plow
    491: ("tools", 0.7),     # chain saw
    596: ("tools", 0.8),     # shovel / spade
    784: ("tools", 1.0),     # screwdriver
    812: ("tools", 0.7),     # spatula
    868: ("tools", 0.8),     # trowel (not in ImageNet but related)
    701: ("tools", 0.8),     # padlock (metal implement)
    462: ("tools", 0.7),     # bucket
    518: ("tools", 0.6),     # crate
    621: ("tools", 0.6),     # ladle
    615: ("tools", 0.6),     # knife
    623: ("tools", 0.7),     # lamp
    654: ("tools", 0.5),     # measuring spoon
    687: ("tools", 0.8),     # nail (fastener)
    694: ("tools", 0.7),     # opener (bottle opener)
    723: ("tools", 0.7),     # plunger
    746: ("tools", 0.8),     # razor
    777: ("tools", 0.7),     # saw
    779: ("tools", 0.8),     # scissors
    895: ("tools", 0.6),     # vacuum (tool-like)
    441: ("tools", 0.7),     # binder (clip)
    413: ("tools", 0.5),     # assault rifle (weapon/tool)
    763: ("tools", 0.7),     # revolver
    764: ("tools", 0.7),     # rifle

    # === BONES / FAUNAL REMAINS ===
    # Skeletal, anatomy-related
    # ImageNet doesn't have many bone classes, use animal-related
    # and objects that resemble bone
    353: ("bones", 0.4),     # gazelle (animal → bones context)
    339: ("bones", 0.3),     # sorrel (horse)
    340: ("bones", 0.3),     # zebra
    341: ("bones", 0.3),     # pig (pork → bones)
    342: ("bones", 0.3),     # boar
    345: ("bones", 0.3),     # ox
    346: ("bones", 0.3),     # water buffalo
    347: ("bones", 0.3),     # bison
    348: ("bones", 0.3),     # ram
    352: ("bones", 0.3),     # impala
    355: ("bones", 0.3),     # llama
    101: ("bones", 0.6),     # tusker (ivory/bone)
    386: ("bones", 0.5),     # elephant
    291: ("bones", 0.5),     # lion (animal → bones)
    297: ("bones", 0.5),     # dingo
    509: ("bones", 0.6),     # conch shell (shell/bone-like)
    907: ("bones", 0.3),     # tusk-related

    # === COINS / NUMISMATICS ===
    # Round, metallic, small objects
    # No direct "coin" class, but related
    531: ("coins", 0.6),     # digital watch (round face)
    826: ("coins", 0.7),     # stopwatch
    892: ("coins", 0.5),     # wall clock (round)
    635: ("coins", 0.6),     # manhole cover (round metal)
    645: ("coins", 0.5),     # matchstick (small)
    702: ("coins", 0.6),     # padlock (metal)
    617: ("coins", 0.5),     # disk (general)
    827: ("coins", 0.6),     # stove (round burners)
    855: ("coins", 0.6),     # thimble (small metal)
    870: ("coins", 0.5),     # token

    # === TEXTILES / FIBERS ===
    # Fabric, clothing, woven materials
    610: ("textiles", 0.9),  # jersey
    617: ("textiles", 0.7),  # kimono
    474: ("textiles", 0.8),  # cardigan
    834: ("textiles", 0.9),  # suit
    841: ("textiles", 0.8),  # sweatshirt
    837: ("textiles", 0.8),  # swimming trunks
    515: ("textiles", 0.7),  # cowboy hat
    529: ("textiles", 0.7),  # diaper
    614: ("textiles", 0.8),  # jean (denim)
    601: ("textiles", 0.8),  # hair net (woven)
    637: ("textiles", 0.9),  # maillot (fabric)
    638: ("textiles", 0.8),  # maillot (tank suit)
    651: ("textiles", 0.9),  # mitten (knitted)
    842: ("textiles", 0.7),  # swimming cap
    859: ("textiles", 0.8),  # tights (hosiery)
    869: ("textiles", 0.9),  # trench coat
    906: ("textiles", 0.7),  # bath towel
    887: ("textiles", 0.7),  # velvet
    440: ("textiles", 0.8),  # blanket (woven)
    457: ("textiles", 0.8),  # bow tie
    468: ("textiles", 0.7),  # cab (not textile, remove?)
    591: ("textiles", 0.6),  # hammock (woven)
    606: ("textiles", 0.6),  # quilt (fabric)

    # === METAL / METALWORK ===
    # Metal objects, shiny/reflective, hardware
    510: ("metal", 0.7),     # container ship (metal)
    511: ("metal", 0.6),     # convertible (metal body)
    555: ("metal", 0.8),     # fire engine (metal)
    556: ("metal", 0.7),     # fire truck
    671: ("metal", 0.8),     # nail (metal fastener)
    593: ("metal", 0.7),     # hand blower (metal)
    603: ("metal", 0.8),     # hand-held fan (metal)
    691: ("metal", 0.8),     # oxygen mask (metal parts)
    725: ("metal", 0.6),     # pole
    755: ("metal", 0.7),     # radiator
    768: ("metal", 0.8),     # safe (metal box)
    795: ("metal", 0.5),     # ski
    804: ("metal", 0.8),     # steel arch bridge
    805: ("metal", 0.7),     # steel drum
    825: ("metal", 0.6),     # stethoscope
    836: ("metal", 0.8),     # suspension bridge
    839: ("metal", 0.7),     # sword (metal blade)
    445: ("metal", 0.8),     # bell (metal)
    454: ("metal", 0.7),     # brass
    488: ("metal", 0.7),     # chain
    489: ("metal", 0.8),     # chain mail
    492: ("metal", 0.7),     # chest (metal box)
    531: ("metal", 0.5),     # clock (metal parts)
    540: ("metal", 0.6),     # doorknob (metal)
    557: ("metal", 0.7),     # flagpole (metal)
    588: ("metal", 0.8),     # handcuffs
    604: ("metal", 0.6),     # harmonica (metal)

    # === STONE / LITHICS ===
    # Rock, stone structures, minerals
    459: ("stone", 0.7),     # breakwater (stone)
    483: ("stone", 0.8),     # castle (stone building)
    497: ("stone", 0.9),     # church (stone)
    534: ("stone", 0.6),     # dam (concrete/stone)
    536: ("stone", 0.7),     # dial
    660: ("stone", 0.7),     # monastery (stone)
    668: ("stone", 0.7),     # mosque (stone)
    698: ("stone", 0.7),     # obelisk (stone)
    716: ("stone", 0.5),     # pedestal
    717: ("stone", 0.6),     # pier (stone)
    728: ("stone", 0.6),     # power (stone pillars)
    835: ("stone", 0.7),     # sundial (stone)
    900: ("stone", 0.8),     # wall (stone)
    919: ("stone", 0.9),     # cliff
    920: ("stone", 0.8),     # rock / mountain
    921: ("stone", 0.9),     # volcano (rock/stone)
    970: ("stone", 0.8),     # alp (mountain/stone)
    972: ("stone", 0.7),     # cliff face
    975: ("stone", 0.5),     # lakeside (stone shores)

    # === GLASS ===
    # Transparent, glass-like objects
    440: ("glass", 0.3),     # beer glass
    504: ("glass", 0.5),     # coffee mug (could be glass)
    572: ("glass", 0.9),     # goblet (glass)
    618: ("glass", 0.4),     # glass jug
    653: ("glass", 0.5),     # measuring cup
    659: ("glass", 0.4),     # mixing bowl (glass)
    737: ("glass", 0.3),     # pot (glass)
    809: ("glass", 0.4),     # soup bowl
    849: ("glass", 0.3),     # teapot (glass)
    883: ("glass", 0.5),     # vase (glass)
    907: ("glass", 0.3),     # water bottle (glass)
    910: ("glass", 0.4),     # water bottle
    968: ("glass", 0.5),     # cup (glass)
    440: ("glass", 0.6),     # wine glass
    907: ("glass", 0.4),     # water jug
    550: ("glass", 0.4),     # espresso (glass)
    629: ("glass", 0.7),     # lens cap (glass related)
    859: ("glass", 0.5),     # window (glass)
    455: ("glass", 0.7),     # bottle (glass)
    898: ("glass", 0.8),     # window shade (glass context)
    440: ("glass", 0.5),     # beer bottle

    # === ORGANIC / NATURAL ===
    # Wood, shell, plant, leather
    423: ("organic", 0.8),   # barrel (wood)
    454: ("organic", 0.6),   # basket (woven organic)
    487: ("organic", 0.7),   # cellular phone case (leather)
    509: ("organic", 0.8),   # conch (shell)
    546: ("organic", 0.7),   # drum (wood/leather)
    552: ("organic", 0.6),   # envelope (paper)
    568: ("organic", 0.8),   # fur coat (organic)
    599: ("organic", 0.7),   # guacamole (organic food)
    624: ("organic", 0.6),   # leather (general)
    648: ("organic", 0.8),   # mushroom (organic)
    723: ("organic", 0.5),   # pine cone
    761: ("organic", 0.5),   # rubber eraser
    839: ("organic", 0.4),   # straw hat (organic)
    924: ("organic", 0.7),   # coral reef
    948: ("organic", 0.6),   # orange (fruit)
    949: ("organic", 0.6),   # lemon
    950: ("organic", 0.6),   # fig
    951: ("organic", 0.6),   # pineapple
    952: ("organic", 0.6),   # banana
    953: ("organic", 0.6),   # pomegranate
    988: ("organic", 0.8),   # ear of corn
    944: ("organic", 0.8),   # artichoke
    945: ("organic", 0.7),   # bell pepper
    946: ("organic", 0.7),   # broccoli
    947: ("organic", 0.7),   # cauliflower
    955: ("organic", 0.7),   # acorn
    956: ("organic", 0.8),   # mushroom
    996: ("organic", 0.7),   # hen-of-the-woods
    997: ("organic", 0.7),   # bolete
    998: ("organic", 0.7),   # stinkhorn
    999: ("organic", 0.7),   # agaric
}


def map_imagenet_to_artifacts(imagenet_probs):
    """Map 1000-class ImageNet probabilities to 9 archaeological categories.

    Uses weighted aggregation: for each ImageNet class that maps to an
    archaeological category, its probability * weight is added to that category.
    Unmapped classes get distributed as a small baseline.

    Args:
        imagenet_probs: numpy array of shape (1000,) with softmax probabilities

    Returns:
        numpy array of shape (9,) with normalized archaeological category probabilities
    """
    import numpy as np

    CATEGORIES = [
        "pottery", "tools", "bones", "coins", "textiles",
        "metal", "stone", "glass", "organic",
    ]
    cat_index = {name: i for i, name in enumerate(CATEGORIES)}
    scores = np.zeros(len(CATEGORIES), dtype=np.float64)

    mapped_mass = 0.0

    for cls_idx, prob in enumerate(imagenet_probs):
        if cls_idx in IMAGENET_TO_ARTIFACT:
            cat_name, weight = IMAGENET_TO_ARTIFACT[cls_idx]
            if cat_name in cat_index:
                scores[cat_index[cat_name]] += float(prob) * weight
                mapped_mass += float(prob)

    # Distribute unmapped probability mass as a small uniform baseline
    unmapped_mass = max(0.0, 1.0 - mapped_mass)
    baseline = unmapped_mass / len(CATEGORIES) * 0.1
    scores += baseline

    # Normalize to sum to 1
    total = scores.sum()
    if total > 0:
        scores = scores / total

    return scores.astype(np.float32)
