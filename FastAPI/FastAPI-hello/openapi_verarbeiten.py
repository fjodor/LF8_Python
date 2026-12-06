# Voraussetzung:
# uvicorn gestartet
# Siehe Anleitung:
# uvicorn main:app --reload

# OpenAPI-Spezifikation herunterladen
url = "http://localhost:8000/openapi.json"

response = requests.get(url)
response.raise_for_status()

# JSON in Python-Objekt umwandeln
openapi_spec = response.json()

# --------------------------------------------------
# 1. Vollständige Spezifikation formatiert ausgeben
# --------------------------------------------------

print("=== Vollständige OpenAPI-Spezifikation ===")
print(json.dumps(
    openapi_spec,
    indent=4,
    ensure_ascii=False
))

# --------------------------------------------------
# 2. Nur oberste Hierarchieebene anzeigen
# --------------------------------------------------

print("\n=== Oberste Hierarchieebene ===")

for key in openapi_spec.keys():
    print(key)

# Informativere Darstellung

print("=== Oberste Hierarchieebene ===")

for key, value in openapi_spec.items():

    if isinstance(value, dict):
        print(f"{key}: dict ({len(value)} Einträge)")
    elif isinstance(value, list):
        print(f"{key}: list ({len(value)} Elemente)")
    else:
        print(f"{key}: {value}")