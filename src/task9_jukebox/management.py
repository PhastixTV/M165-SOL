# Jukebox Management - Songs hinzufügen, ändern und löschen.
# Beim Hinzufügen sind Name und Interpret Pflicht, Album/Genre/Jahr sind optional.
# Zum Ändern oder Löschen wird der Song zuerst gesucht und ausgewählt.

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_connection_string
from dao_song import Dao_song
from song import Song

def suchen_und_auswählen(dao):
    print("(Suchfelder leer lassen, um sie zu ignorieren)")
    name = input("  Suche Name: ").strip()
    artist = input("  Suche Interpret: ").strip()
    treffer = dao.search(name=name, artist=artist)

    if len(treffer) == 0:
        print("Keine Songs gefunden.")
        return None
    if len(treffer) == 1:
        return treffer[0]

    print("\n" + str(len(treffer)) + " Treffer:")
    nr = 1
    for song in treffer:
        print("  " + str(nr) + ". " + str(song))
        nr = nr + 1
    wahl = input("Nummer wählen (oder Enter zum Abbrechen): ").strip()
    if wahl.isdigit() and 1 <= int(wahl) <= len(treffer):
        return treffer[int(wahl) - 1]
    return None

def song_hinzufügen(dao):
    print("\n--- Song hinzufügen ---")
    name = ""
    while name == "":
        name = input("Name (Pflicht): ").strip()
    artist = ""
    while artist == "":
        artist = input("Interpret (Pflicht): ").strip()
    album = input("Album (optional): ").strip()
    if album == "":
        album = None
    genre = input("Genre (optional): ").strip()
    if genre == "":
        genre = None
    jahr_text = input("Erscheinungsjahr (optional): ").strip()
    if jahr_text.isdigit():
        jahr = int(jahr_text)
    else:
        jahr = None

    audio_pfad = input("Pfad zu Audiofile (optional, Enter = überspringen): ").strip()
    audio_id = None
    if audio_pfad != "" and os.path.exists(audio_pfad):
        audio_id = dao.store_audio(audio_pfad)
        print("  Audiofile in GridFS gespeichert.")

    song = Song(name, artist, album, genre, jahr, audio_file_id=audio_id)
    neue_id = dao.insert(song)
    print("Gespeichert:", song, "(id=" + str(neue_id) + ")")

def song_ändern(dao):
    print("\n--- Song ändern ---")
    song = suchen_und_auswählen(dao)
    if song is None:
        return
    print("Gewählt:", song)
    print("(Enter = Wert nicht ändern)")

    eingabe = input("Name [" + str(song.name) + "]: ").strip()
    if eingabe != "":
        song.name = eingabe
    eingabe = input("Interpret [" + str(song.artist) + "]: ").strip()
    if eingabe != "":
        song.artist = eingabe
    eingabe = input("Album [" + str(song.album) + "]: ").strip()
    if eingabe != "":
        song.album = eingabe
    eingabe = input("Genre [" + str(song.genre) + "]: ").strip()
    if eingabe != "":
        song.genre = eingabe
    eingabe = input("Jahr [" + str(song.year) + "]: ").strip()
    if eingabe.isdigit():
        song.year = int(eingabe)

    geändert = dao.update(song)
    print(str(geändert) + " Song aktualisiert:", song)

def song_löschen(dao):
    print("\n--- Song löschen ---")
    song = suchen_und_auswählen(dao)
    if song is None:
        return
    antwort = input('"' + str(song) + '" wirklich löschen? (ja/nein): ').strip().lower()
    if antwort in ["ja", "j", "yes", "y"]:
        dao.delete(song._id)
        print("Gelöscht.")
    else:
        print("Abgebrochen.")

def main():
    dao = Dao_song(get_connection_string())

    while True:
        print("\n=== Jukebox Management ===")
        print("1) Song hinzufügen")
        print("2) Song ändern")
        print("3) Song löschen")
        print("0) Beenden")
        wahl = input("Auswahl: ").strip()

        if wahl == "0":
            print("Auf Wiedersehen.")
            return
        elif wahl == "1":
            song_hinzufügen(dao)
        elif wahl == "2":
            song_ändern(dao)
        elif wahl == "3":
            song_löschen(dao)
        else:
            print("Ungültige Auswahl.")

try:
    main()
except (KeyboardInterrupt, EOFError):
    print("\nBeendet.")
