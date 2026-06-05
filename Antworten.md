
## Aufgabe 1.1 - Was bedeutet ODM?

ODM steht für **Object-Document-Mapper** (Objekt-Dokument-Abbildung).

Ein ODM ist die Verbindung zwischen den Objekten/Klassen im Programmcode und den
Dokumenten in einer NoSQL-Datenbank wie MongoDB. Es nimmt einem also die Arbeit ab,
ein Objekt von Hand in ein Dokument umzuwandeln und wieder zurück.

Funktionen von einem ODM:

- Es wandelt ein Objekt beim Speichern in ein Dokument um und beim Laden wieder
  zurück in ein Objekt (Mapping).
- Man kann ein Schema festlegen (welche Felder, welcher Datentyp, was Pflicht ist)
  und die Daten werden vor dem Speichern geprüft.
- Es bietet einfache Methoden für CRUD (Create, Read, Update, Delete), damit man
  nicht jedes Mal die rohen Datenbankbefehle schreiben muss.

Das Gegenstück bei relationalen Datenbanken (mit Tabellen) heisst **ORM**
(Object-Relational-Mapper), z.B. Hibernate oder Entity Framework. Ein ORM bildet
auf Tabellen ab, ein ODM auf Collections/Dokumente.

Bekannte ODMs für MongoDB sind z.B. **Mongoose** (JavaScript) oder **MongoEngine**
(Python).

> In diesem Projekt arbeiten wir bewusst direkt mit dem Treiber PyMongo (kein
> fertiges ODM), damit man die MongoDB-Grundlagen versteht. Das Mapping
> "eine Klasse = ein Dokument" setzen wir aber bei den Klassen (Power, Joke, Song)
> und beim DAO selber von Hand um.

---

## Aufgabe 7.1 - Beobachtungen zu GridFS

Beim Speichern einer Datei mit GridFS (`fs.put(...)`) habe ich beobachtet, wie
MongoDB die Datei ablegt. Die Antworten stammen aus dem Programm `file_store.py`.

### 7.1.1 - Welche Collections werden erstellt?

GridFS legt zwei Collections an (Standardname "fs"):

- **fs.files** - hier steht ein Dokument pro Datei mit den Metadaten
  (`_id`, `filename`, `length`, `chunkSize`, `uploadDate`).
- **fs.chunks** - hier liegen die eigentlichen Daten der Datei, aufgeteilt in
  Stücke (Chunks). Standardmässig ist ein Chunk 255 KB gross.

### 7.1.2 - Wie werden die Dokumente miteinander verbunden?

Zu einer Datei gehören ein fs.files-Dokument und ein oder mehrere fs.chunks-Dokumente.
Die Verbindung läuft über das Feld **files_id** in den Chunks: dieses `files_id` ist
gleich der **_id** vom passenden fs.files-Dokument (also wie ein Fremdschlüssel).

Zusätzlich gibt es im Chunk noch das Feld **n**. Das nummeriert die Chunks
(0, 1, 2, ...), damit die Datei beim Lesen wieder in der richtigen Reihenfolge
zusammengesetzt wird.

### 7.1.3 - In welcher Codierung werden die Rohdaten gespeichert?

Die Rohdaten stehen im Feld **data** der fs.chunks-Dokumente und sind vom
BSON-Typ **Binary** (also binär / "BinData"). In Python bekommt man sie als `bytes`
zurück.

Es wird also keine Textcodierung wie UTF-8 und auch kein Base64 verwendet, sondern
die Bytes der Datei werden 1:1 binär gespeichert. Darum kann man auch beliebige
Dateien wie Bilder oder PDFs ohne Probleme speichern.
