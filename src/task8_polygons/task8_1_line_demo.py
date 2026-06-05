# Aufgabe 8.1 - den Pillow-Beispielcode anschauen.
#
# Der Code aus der Aufgabe:
#   im = Image.new(mode="RGB", size=(200, 200))   -> neues 200x200 Bild (schwarz)
#   draw = ImageDraw.Draw(im)                       -> Zeichenfläche
#   draw.line((100, 200, 150, 180), fill=0x00ffff, width=3)  -> eine Linie
#   im.show()                                       -> Bild anzeigen
#
# Wichtig:
#   - der Punkt (0,0) ist oben links, y geht nach unten
#   - fill ist die Farbe (0x00ffff ist Cyan, im Format 0xRRGGBB)
#   - draw.line((x1, y1, x2, y2)) zeichnet eine Linie von Punkt 1 zu Punkt 2
#
# Dieses Programm zeichnet die Beispiel-Linie und speichert sie als PNG.

import os
from PIL import Image, ImageDraw

def main():
    im = Image.new(mode="RGB", size=(200, 200))
    draw = ImageDraw.Draw(im)
    draw.line((100, 200, 150, 180), fill=0x00ffff, width=3)

    pfad = os.path.join(os.path.dirname(__file__), "line_demo.png")
    im.save(pfad)
    print("Linie gezeichnet und gespeichert:", pfad)

main()
