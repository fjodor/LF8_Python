import requests
import json

url = "https://nominatim.openstreetmap.org/search"

params = {
    "q": "Dresden Hauptbahnhof",
    "format": "jsonv2"
}

headers = {}
# headers = {"User-Agent": "LF8"}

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

# Aufgabe: XML abrufen statt JSON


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
#   ...
    print()

# Wie kommt JSON in Python an?

print(type(daten))
print(type(daten[0]))
print(daten[0].keys())
