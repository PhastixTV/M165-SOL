# Die Neighborhood-Polygone aus der DB zeichnen.
# Die Collection neighborhoods speichert pro Dokument eine Geometrie (Polygon oder
# MultiPolygon). Die Koordinaten ([lng, lat]) ergeben verbunden ein Polygon.
# Man kann ein einzelnes Polygon oder alle zusammen in einem Bild zeichnen.
#
# Weil Längen-/Breitengrade keine Pixel sind, müssen wir die Koordinaten zuerst
# auf die Bildgrösse umrechnen. Die y-Achse wird gespiegelt (Norden ist oben,
# Pixel-y geht aber nach unten).
#
# Aufruf:
#   python src/task8_polygons/draw_polygons.py single [name]
#   python src/task8_polygons/draw_polygons.py all

import sys, os, random
from PIL import Image, ImageDraw
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client, RESTAURANT_DB

ORDNER = os.path.dirname(__file__)
GROESSE = 1000
RAND = 20

def ringe_holen(geometry):
    ringe = []
    typ = geometry.get("type")
    coords = geometry.get("coordinates", [])
    if typ == "Polygon":
        for ring in coords:
            ringe.append(ring)
    elif typ == "MultiPolygon":
        for polygon in coords:
            for ring in polygon:
                ringe.append(ring)
    return ringe

def grenzen_berechnen(alle_ringe):
    xs = []
    ys = []
    for ring in alle_ringe:
        for punkt in ring:
            xs.append(punkt[0])
            ys.append(punkt[1])
    return min(xs), min(ys), max(xs), max(ys)

def macht_umrechner(grenzen):
    min_x, min_y, max_x, max_y = grenzen
    breite = (max_x - min_x) or 0.000001
    höhe = (max_y - min_y) or 0.000001
    massstab = (GROESSE - 2 * RAND) / max(breite, höhe)

    def umrechnen(punkt):
        x = RAND + (punkt[0] - min_x) * massstab
        y = RAND + (max_y - punkt[1]) * massstab
        return (x, y)

    return umrechnen

def ringe_zeichnen(draw, ringe, umrechnen, rand_farbe, füllung=None):
    for ring in ringe:
        pixel = []
        for punkt in ring:
            pixel.append(umrechnen(punkt))
        if len(pixel) >= 2:
            draw.polygon(pixel, outline=rand_farbe, fill=füllung)

def einzelnes_zeichnen(col, name):
    if name:
        doc = col.find_one({"name": name})
    else:
        doc = col.find_one()
    if not doc:
        print('Neighborhood "' + str(name) + '" nicht gefunden.')
        return

    ringe = ringe_holen(doc["geometry"])
    umrechnen = macht_umrechner(grenzen_berechnen(ringe))

    im = Image.new("RGB", (GROESSE, GROESSE), "white")
    draw = ImageDraw.Draw(im)
    ringe_zeichnen(draw, ringe, umrechnen, (0, 80, 200), (180, 210, 255))

    pfad = os.path.join(ORDNER, "polygon_single.png")
    im.save(pfad)
    print('Polygon "' + doc["name"] + '" gezeichnet ->', pfad)

def alle_zeichnen(col):
    docs = list(col.find({}, {"geometry": 1, "name": 1}))

    alle_ringe = []
    for d in docs:
        for ring in ringe_holen(d["geometry"]):
            alle_ringe.append(ring)
    umrechnen = macht_umrechner(grenzen_berechnen(alle_ringe))

    im = Image.new("RGB", (GROESSE, GROESSE), "white")
    draw = ImageDraw.Draw(im)

    random.seed(42)
    for d in docs:
        farbe = (random.randint(40, 220), random.randint(40, 220), random.randint(40, 220))
        ringe_zeichnen(draw, ringe_holen(d["geometry"]), umrechnen, farbe)

    pfad = os.path.join(ORDNER, "polygon_all.png")
    im.save(pfad)
    print("Alle", len(docs), "Neighborhoods gezeichnet ->", pfad)

def main():
    col = get_client()[RESTAURANT_DB]["neighborhoods"]

    if len(sys.argv) > 1:
        modus = sys.argv[1]
    else:
        modus = "all"

    if modus == "single":
        if len(sys.argv) > 2:
            name = sys.argv[2]
        else:
            name = None
        einzelnes_zeichnen(col, name)
    else:
        alle_zeichnen(col)

main()
