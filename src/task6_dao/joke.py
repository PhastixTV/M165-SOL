# Aufgabe 6.2.1 - Klasse Joke.
# Attribute:
#   text     - der Text vom Witz
#   category - Liste von Kategorien, zu denen der Witz gehört
#   author   - wer den Witz geschrieben hat

class Joke:
    def __init__(self, text, category, author, _id=None):
        if _id is not None:
            self._id = _id
        self.text = text
        self.category = category
        self.author = author

    def to_dict(self):
        daten = {"text": self.text, "category": self.category, "author": self.author}
        if hasattr(self, "_id"):
            daten["_id"] = self._id
        return daten

    def __str__(self):
        return ("Joke(author=" + str(self.author) + ", category=" + str(self.category)
                + ", text=" + str(self.text) + ")")
