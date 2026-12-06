import requests
import folium

url = "https://nominatim.openstreetmap.org/search"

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

data = response.json()

# Ersten Treffer verwenden

ort = data[0]

lat = float(ort["lat"])
lon = float(ort["lon"])

karte = folium.Map(
    location = [lat, lon],
    zoom_start=17,
    tiles = "OpenStreetMap"
)

folium.Marker(
    [lat, lon],
    popup = "Dresden Hauptbahnhof"
).add_to(karte)

# HTML speichern
karte.save("dresden_hbf.html")
print("Karte gespeichert.")

import webbrowser
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler

# HTTP-Server starten
def start_server():
    server = HTTPServer(("localhost", 8000), SimpleHTTPRequestHandler)
    server.serve_forever()

thread = threading.Thread(target=start_server, daemon = True)
thread.start()

webbrowser.open("http://localhost:8000/dresden_hbf.html")

# Alternative: OpenStreetMap öffnen

lat = float(ort["lat"])
lon = float(ort["lon"])

webbrowser.open(
    f"https://www.openstreetmap.org/?mlat={lat}&mlon={lon}#map=17/{lat}/{lon}"
)
