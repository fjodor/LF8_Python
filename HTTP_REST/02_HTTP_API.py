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

# Auf einzelne Daten gezielt zugreifen

# Antwort zuweisen ...
daten = response.json()

# Alles anzeigen
# print(daten)

# Gezielt auf einzelne Elemente zugreifen

print(daten[0]["display_name"])
