# yt-dlp-transcripts -u "https://www.youtube.com/watch?v=VIDEO_ID" -o output.csv


from youtube_transcript_api import YouTubeTranscriptApi

ytt_api = YouTubeTranscriptApi()
ytt_api.fetch(video_id="2dfMUtHlQik")