import requests
import json

response = requests.get("https://www.heise.de")

print(response.status_code)
print(response.headers["Content-Type"])
print(response.text[:500])

html = response.text.replace("><", ">\n<")
print(html[:5000])

with open("heise.html", "w", encoding="utf-8") as f:
    f.write(response.text)

# Suche nach Schlagzeilen in heise.html, z. B. "Nvidia" oder "Kryptografie"

# HTTP transportiert Daten.
# Das können HTML-Seiten, Bilder, PDFs oder JSON sein.

#------------------------------------------#
# httpbin.org

# GET

response = requests.get("https://httpbin.org/get")

print(response)
print(response.headers["Content-Type"])
print(response.text)

# httpbin schickt die Anfrage praktisch zurück.

# POST

daten = {
    "name": "Max",
    "alter": 18
}

response = requests.post(
    "https://httpbin.org/post",
    json=daten
)

# print(response.json())

response.json()["json"]

print(json.dumps(
    response.json()
))

# Formatieren mit ident = 4
# Umlaute korrekt darstellen: ensure_ascii = False

print(json.dumps(
        response.json(),
        indent = 4,
        ensure_ascii = False))


# PUT

daten = {
    "id": 1,
    "name": "Max Mustermann"
}

response = requests.put(
    "https://httpbin.org/put",
    json=daten
)

# print(response.json())

response.json()["json"]

print(json.dumps(
        response.json(),
        indent = 4,
        ensure_ascii = False))


# PATCH

daten = {
    "name": "Max Mustermann"
}

response = requests.patch(
    "https://httpbin.org/patch",
    json=daten
)

# print(response.json())

response.json()["json"]

print(json.dumps(
        response.json(),
        indent = 4,
        ensure_ascii = False))

# DELETE

response = requests.delete(
    "https://httpbin.org/delete"
)

# "Ich habe eine Delete-Anfrage erhalten"

response.json()["json"]

print(json.dumps(
        response.json(),
        indent = 4,
        ensure_ascii = False))

# Geht es konkreter? Was soll gelöscht werden?
# Identifikation steckt in der URL

# response = requests.delete(
#     "https://httpbin.org/delete/users/42"
# )

# Diese URL gibt es leider nicht;
# der Endpunkt heißt in httpbin.org nur: /delete

# response.json()["json"]

# Kein gültiges JSON

# print(json.dumps(
#         response.json(),
#        indent = 4,
#        ensure_ascii = False))

# Den Grund erfahren wir so:
# print(response.status_code)
