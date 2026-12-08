import requests
import json

url = "https://nominatim.openstreetmap.org/search"

# XML
params = {
    "q": "Dresden Hauptbahnhof",
    "format": "jsonv2"
}

# headers = {}
headers = {"User-Agent": "LF8"}

response = requests.get(
    url,
    params = params,
    headers = headers)

if response.status_code == 200:
    # print(response.json())
    # print(json.dumps(response.json()))

    # indent und ASCII Codierung
    print(json.dumps(
        response.json(),
        indent = 4,
        ensure_ascii = False))
else:
    print(f'Fehler: {response.status_code}\n{response.content}')

# Als Datei speichern

if response.status_code == 200:
    ergebnis = json.dumps(
        response.json(),
        indent = 4,
        ensure_ascii = False)

with open("dd_hbf.txt", "w", encoding="utf-8") as f:
    f.write(ergebnis)


# Das ist immer noch HTTP. Was ist jetzt anders?
#   Ressource statt Webseite
#   (JSON statt HTML)
#   Maschinelle Verarbeitung

# Auf einzelne Daten gezielt zugreifen

# Antwort zuweisen ...
daten = response.json()

# Alles anzeigen
# print(daten)

# Gezielt auf einzelne Elemente zugreifen

for treffer in daten:
    print(treffer["display_name"])
    print(treffer["lat"])
    print(treffer["lon"])
    print()

# Aufgabe: Kategorie, Typ, Adress-Typ abfragen

for treffer in daten:
    print(treffer["display_name"])
    print(treffer["category"])
    print(treffer["type"])
    print(treffer["addresstype"])
    print()

# category und addresstype sind hier gleich
# category entspricht OSM-Schlüssel (Key)
# addresstype: Welche Rolle nimmt das Objekt in einer Adresse ein
# addresstype: Wie klassifiziert Nomatim es bei der Adressbildung

# Beispiel, wo sich category und addresstype unterscheiden:
# {
#   "category": "boundary",
#   "type": "administrative",
#   "addresstype": "city",
#   "name": "Dresden"
# }

# category + type → „Was ist das technisch in OSM?“
# addresstype → „Welchen Bestandteil einer Adresse stellt es dar?“

# Wie kommt JSON in Python an?

print(type(data))
print(type(data[0]))
print(data[0].keys())
