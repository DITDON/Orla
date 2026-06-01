import yt_dlp
import json

def download_video(url):

    ydl_opts = {
    "format": "bestvideo+bestaudio/best",
    "merge_output_format": "mp4",
    "outtmpl": "downloads/%(title)s.%(ext)s"
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)

    video_data = {
    "title": info["title"],
    "url": url,
    "status": "downloaded"
    }

    try:
        with open("data/videos.json", "r") as f:
            videos = json.load(f)
    except:
        videos = []

    videos.append(video_data)

    with open("data/videos.json", "w") as f:
        json.dump(videos, f, indent=4)

    return {
        "title": info["title"]
}