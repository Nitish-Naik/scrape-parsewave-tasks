from yt_dlp import YoutubeDL
import csv

channel_url = "https://www.youtube.com/@starterstory/videos"  # or channel ID URL

ydl_opts = {
    "quiet": True,
    "extract_flat": True,   # do NOT download videos, only metadata
    "skip_download": True
}

with YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(channel_url, download=False)

videos = []

# If it's a channel, yt-dlp returns entries inside 'entries'
for entry in info.get("entries", []):
    title = entry.get("title")
    url = entry.get("url")        # this is video ID
    full_url = f"{url}"

    videos.append({"title": title, "url": full_url})

# Print results
for v in videos:
    print(v["title"], " -> ", v["url"])


with open("videos.csv", "w", newline="", encoding="utf8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "URL"])
    i=0
    for v in videos:
        writer.writerow([i, v["title"], v["url"]])
        i += 1