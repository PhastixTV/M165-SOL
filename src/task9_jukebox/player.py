# Jukebox Player - Songs suchen, in eine Playlist legen und abspielen.
# Die Suche ignoriert Gross-/Kleinschreibung, findet Teiltreffer und kann mehrere
# Felder kombinieren. Die Playlist spielt der Reihe nach ab (first in first out);
# ist sie leer, kommt ein zufälliger Song.
#
# Die Suche steckt im DAO. Das Abspielen machen wir hier: hat ein Song ein
# Audiofile (in GridFS), laden wir es herunter und öffnen es mit dem Standard-
# Player von Windows. Sonst wird das Abspielen nur simuliert (Text ausgeben).

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_connection_string
from dao_song import Dao_song

ABSPIEL_ORDNER = os.path.join(os.path.dirname(__file__), "_playback")

class Player:
    def __init__(self, dao):
        self.dao = dao
        self.playlist = []

    def suchen(self):
        print("(Suchfelder leer lassen, um sie zu ignorieren)")
        name = input("  Name: ").strip()
        artist = input("  Interpret: ").strip()
        album = input("  Album: ").strip()
        genre = input("  Genre: ").strip()
        treffer = self.dao.search(name=name, artist=artist, album=album, genre=genre)

        print("\n" + str(len(treffer)) + " Treffer:")
        nr = 1
        for song in treffer:
            print("  " + str(nr) + ". " + str(song))
            nr = nr + 1
        return treffer

    def zur_playlist(self, treffer):
        if len(treffer) == 0:
            return
        wahl = input("Nummer zum Hinzufügen (Enter = abbrechen): ").strip()
        if wahl.isdigit() and 1 <= int(wahl) <= len(treffer):
            song = treffer[int(wahl) - 1]
            self.playlist.append(song)
            print("Zur Playlist hinzugefügt:", song)

    def playlist_anzeigen(self):
        if len(self.playlist) == 0:
            print("Playlist ist leer.")
            return
        print("Playlist (Reihenfolge des Abspielens):")
        nr = 1
        for song in self.playlist:
            print("  " + str(nr) + ". " + str(song))
            nr = nr + 1

    def nächsten_spielen(self):
        if len(self.playlist) > 0:
            song = self.playlist.pop(0)
        else:
            song = self.dao.get_random()
            if song is None:
                print("Keine Songs in der Datenbank.")
                return
            print("(Playlist leer -> zufälliger Song)")

        self.abspielen(song)

    def abspielen(self, song):
        print("\n>>> Now playing:", song)
        datei = self.dao.extract_audio(song.audio_file_id, ABSPIEL_ORDNER)
        if datei is None:
            print("    (kein Audiofile hinterlegt - Wiedergabe wird simuliert)")
            return
        print("    Audiofile:", datei)
        try:
            os.startfile(datei)
        except AttributeError:
            print("    (os.startfile gibt es nur unter Windows)")

def main():
    dao = Dao_song(get_connection_string())
    player = Player(dao)

    while True:
        print("\n=== Jukebox Player ===")
        print("1) Suchen & zur Playlist hinzufügen")
        print("2) Playlist anzeigen")
        print("3) Nächsten Song abspielen")
        print("0) Beenden")
        wahl = input("Auswahl: ").strip()

        if wahl == "0":
            print("Auf Wiedersehen.")
            return
        elif wahl == "1":
            treffer = player.suchen()
            player.zur_playlist(treffer)
        elif wahl == "2":
            player.playlist_anzeigen()
        elif wahl == "3":
            player.nächsten_spielen()
        else:
            print("Ungültige Auswahl.")

try:
    main()
except (KeyboardInterrupt, EOFError):
    print("\nBeendet.")
