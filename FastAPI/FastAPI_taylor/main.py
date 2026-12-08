from fastapi import FastAPI, HTTPException

app = FastAPI()

albums = [
    {"id": 1, "title": "Taylor Swift", "year": 2006},
    {"id": 2, "title": "Fearless", "year": 2008},
    {"id": 3, "title": "Red", "year": 2012},
#    {"id": 4, "title": "1989", "year": 2014},
#    {"id": 5, "title": "Reputation", "year": 2017},
#    {"id": 6, "title": "Lover", "year": 2019},
#    {"id": 7, "title": "Midnights", "year": 2022},
#    {"id": 8, "title": "The Tortured Poets Department", "year": 2024}
]

@app.get("/albums")
def get_albums():
    return albums


@app.get("/albums/{album_id}")
def get_album(album_id: int):
    for album in albums:
        if album["id"] == album_id:
            return album

    raise HTTPException(status_code=404, detail="Album nicht gefunden")


@app.post("/albums")
def add_album(album: dict):
    albums.append(album)
    return album


@app.delete("/albums/{album_id}")
def delete_album(album_id: int):
    for i, album in enumerate(albums):
        if album["id"] == album_id:
            return albums.pop(i)

    raise HTTPException(status_code=404, detail="Album nicht gefunden")
