# Aufgabe 9.1.1 - Klasse für die Songs.
# Pflicht:   name (Stück), artist (Interpret)
# Optional:  album, genre, year (Erscheinungsjahr)
# Zusätzlich kann ein Song auf das gespeicherte Audiofile in GridFS zeigen
# (audio_file_id), damit der Player es abspielen kann.

class Song:
    def __init__(self, name, artist, album=None, genre=None, year=None,
                 audio_file_id=None, _id=None):
        if _id is not None:
            self._id = _id
        self.name = name
        self.artist = artist
        self.album = album
        self.genre = genre
        self.year = year
        self.audio_file_id = audio_file_id

    def to_dict(self):
        daten = {
            "name": self.name,
            "artist": self.artist,
            "album": self.album,
            "genre": self.genre,
            "year": self.year,
            "audio_file_id": self.audio_file_id
        }
        if hasattr(self, "_id"):
            daten["_id"] = self._id
        return daten

    def __str__(self):
        text = '"' + str(self.name) + '" - ' + str(self.artist)
        if self.album:
            text = text + " [" + str(self.album) + "]"
        if self.genre:
            text = text + " (" + str(self.genre) + ")"
        if self.year:
            text = text + " " + str(self.year)
        return text
