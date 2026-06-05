# Aufgabe 3.2 - die Top 3 Restaurants mit dem höchsten durchschnittlichen Score.
# Dafür braucht man eine Aggregation:
#   $unwind  - die grades-Liste aufteilen (pro Bewertung eine Zeile)
#   $group   - pro Restaurant den Durchschnitt rechnen
#   $sort    - absteigend sortieren
#   $limit   - nur die ersten 3

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from common.db import get_client, RESTAURANT_DB

def main():
    col = get_client()[RESTAURANT_DB]["restaurants"]

    pipeline = [
        {"$unwind": "$grades"},
        {"$group": {
            "_id": "$_id",
            "name": {"$first": "$name"},
            "borough": {"$first": "$borough"},
            "schnitt": {"$avg": "$grades.score"},
            "anzahl": {"$sum": 1}
        }},
        {"$sort": {"schnitt": -1}},
        {"$limit": 3}
    ]

    top = list(col.aggregate(pipeline))

    print("Top 3 Restaurants nach durchschnittlichem Score:\n")
    platz = 1
    for doc in top:
        print(str(platz) + ". " + doc["name"] + " (" + doc["borough"] + ")")
        print("   Durchschnitt: " + str(round(doc["schnitt"], 2))
              + " (aus " + str(doc["anzahl"]) + " Bewertungen)")
        platz = platz + 1

main()
