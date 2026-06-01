from fastapi import FastAPI
from pydantic import BaseModel
from urllib.parse import urlparse
import json
from fastapi.middleware.cors import CORSMiddleware

from downloader import download_video

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    url: str

@app.post("/generate")
def generate(video: VideoRequest):

    if (
        "youtube.com" not in video.url
        and
        "youtu.be" not in video.url
    ):
        return {
            "error": "Invalid URL"
        }

    result = download_video(video.url)

    return {
        "message": "Downloaded successfully",
        "title": result["title"]
    }

@app.get("/videos")
def get_videos():

    try:
        with open("data/videos.json", "r") as f:
            videos = json.load(f)

        return videos

    except:
        return []