# Aufgabe 4.1 - eine Umgebungsvariable in Python lesen.
# Als Beispiel lesen wir die Variable PATH aus und geben sie aus.
# In Python geht das über os.environ.

import os

def main():
    path = os.environ.get("PATH", "")

    print("Inhalt der Umgebungsvariable PATH:\n")
    teile = path.split(os.pathsep)
    for teil in teile:
        if teil != "":
            print(" -", teil)

    print("\nAnzahl Einträge:", len([t for t in teile if t != ""]))

main()
