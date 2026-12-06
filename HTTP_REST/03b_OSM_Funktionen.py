import requests
import folium
import webbrowser
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler

def suche_ort(ortsname):
    """
    Liefert die Koordinaten des ersten Nominatim-Treffers.
    """

    url = "https://nominatim.openstreetmap.org/search"

    params = {
        "q": ortsname,
        "format": "jsonv2"
    }

    headers = {
        "User-Agent": "LF8"
    }

    response = requests.get(
        url,
        params=params,
        headers=headers
    )

    daten = response.json()

    if len(daten) == 0:
        raise ValueError(f"Ort nicht gefunden: {ortsname}")

    erster_treffer = daten[0]

    lat = float(erster_treffer["lat"])
    lon = float(erster_treffer["lon"])

    return lat, lon


def erstelle_karte(lat, lon, zoom=17):
    """
    Erzeugt eine Folium-Karte.
    """

    karte = folium.Map(
        location=[lat, lon],
        zoom_start=zoom,
        tiles="OpenStreetMap"
    )

    folium.Marker(
        [lat, lon]
    ).add_to(karte)

    return karte


def zeige_karte(karte,
                dateiname="karte.html",
                port=8000):
    """
    Speichert die Karte als HTML-Datei,
    startet einen lokalen Webserver
    und öffnet die Karte im Browser.
    """

    karte.save(dateiname)

    def start_server():
        server = HTTPServer(
            ("localhost", port),
            SimpleHTTPRequestHandler
        )
        server.serve_forever()

    threading.Thread(
        target=start_server,
        daemon=True
    ).start()

    webbrowser.open(
        f"http://localhost:{port}/{dateiname}"
    )

    input("Zum Beenden Enter drücken...")


def zeige_ort(ortsname):
    """
    Sucht einen Ort und zeigt ihn auf einer Karte an.
    """

    lat, lon = suche_ort(ortsname)

    karte = erstelle_karte(lat, lon)

    zeige_karte(karte)


# ==================================================
# Hier nur den Ortsnamen ändern:
# ==================================================

zeige_ort("Dresden Hauptbahnhof")
