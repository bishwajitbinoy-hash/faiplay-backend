from fastapi import FastAPI, Query
from ytmusicapi import YTMusic

app = FastAPI()
ytmusic = YTMusic()

@app.get("/api/search")
def search_songs(q: str = Query(..., min_length=1)):
    results = ytmusic.search(q, filter="songs", limit=20)
    
    songs = []
    for item in results:
        songs.append({
            "videoId": item.get("videoId"),
            "title": item.get("title"),
            "artist": item["artists"][0]["name"] if item.get("artists") else "Unknown",
            "duration": item.get("duration", "0:00"),
            "thumbnail": item["thumbnails"][-1]["url"] if item.get("thumbnails") else ""
        })
    return {"status": "success", "data": songs}
