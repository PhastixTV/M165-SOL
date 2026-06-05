# Klasse für das DAO-Beispiel (Vorlage aus /m165/software/dao).
# Ein Room wird 1:1 zu einem Dokument in MongoDB.

class Room:
    def __init__(self, name, seats, is_reservable, _id=None):
        if _id is not None:
            self._id = _id
        self.name = name
        self.seats = seats
        self.is_reservable = is_reservable

    def __str__(self):
        _id = getattr(self, "_id", None)
        return ("Room(name=" + str(self.name) + ", seats=" + str(self.seats)
                + ", reservable=" + str(self.is_reservable) + ", _id=" + str(_id) + ")")
