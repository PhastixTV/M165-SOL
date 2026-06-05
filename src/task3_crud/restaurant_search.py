# Gemeinsame Suche für die Restaurant-Programme.
# - Suche nach Name und Küche (cuisine)
# - leere Felder werden ignoriert
# - Teiltreffer, Gross-/Kleinschreibung egal

import re

def restaurants_suchen(col, name="", cuisine="", limit=50):
    abfrage = {}

    if name.strip() != "":
        abfrage["name"] = {"$regex": re.escape(name.strip()), "$options": "i"}

    if cuisine.strip() != "":
        abfrage["cuisine"] = {"$regex": re.escape(cuisine.strip()), "$options": "i"}

    if abfrage == {}:
        return []

    return list(col.find(abfrage).limit(limit))

def restaurant_text(doc):
    adr = doc.get("address", {})
    ort = (adr.get("building", "") + " " + adr.get("street", "")).strip()
    return (doc.get("name", "?") + "  [" + doc.get("cuisine", "?") + "]  - "
            + doc.get("borough", "?") + ", " + ort)
