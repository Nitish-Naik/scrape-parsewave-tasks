import pandas as pd
from yt_dlp import YoutubeDL

def scrape_youtube_playlist(playlist_url, output_csv="playlist_videos.csv"):
    """
    Scrapes all video titles and links from a YouTube playlist
    and saves them into a CSV file.
    """
    ydl_opts = {
        'extract_flat': True,  # Only get metadata, no downloads
        'skip_download': True,
        'quiet': True          # Suppress verbose logs
    }

    print(f"🔍 Extracting playlist data from: {playlist_url}")

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(playlist_url, download=False)
        videos = info.get('entries', [])
    
    if not videos:
        print("⚠️ No videos found in this playlist.")
        return

    # Prepare structured data
    data = []
    for i, video in enumerate(videos, 1):
        title = video.get('title')
        video_id = video.get('id')
        video_url = f"https://www.youtube.com/watch?v={video_id}"
        data.append({
            "Index": i,
            "Title": title,
            "URL": video_url
        })

    # Save to CSV
    df = pd.DataFrame(data)
    df.to_csv(output_csv, index=False, encoding='utf-8')
    
    print(f"✅ Saved {len(data)} videos to '{output_csv}'")

    # Print first few rows for preview
    print("\n📄 Sample data:")
    print(df.head())

# Example usage
if __name__ == "__main__":
    playlist_url = "https://www.youtube.com/playlist?list=PLdpzxOOAlwvIKMhk8WhzN1pYoJ1YU8Csa"
    scrape_youtube_playlist(playlist_url)
