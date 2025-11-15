from youtube_transcript_api import YouTubeTranscriptApi
from fetch_ids import get_video_ids
import pandas as pd
df = pd.read_csv("starter_story_playlist.csv")

video_ids = get_video_ids(df)
def get_transcript(video_id: str):
    ytt_api = YouTubeTranscriptApi()
    a = ytt_api.fetch(video_id=video_id)
    length = len(a.snippets)
    with open("transcript1.csv", "a") as f:
        for i in range(length):
            f.writelines(a.snippets[i].text)
            f.write("\n")
        f.close()

for i in video_ids:
    get_transcript(i)

print("------------------ transcipt finish --------------------")
