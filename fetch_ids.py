import pandas as pd
df = pd.read_csv("starter_story_playlist.csv")

def get_video_ids(df) -> list:
    parts = df['URL'].str.split("v=")

    video_ids = parts.apply(lambda lst: lst[-1])

    return video_ids.to_list()

print(get_video_ids(df))

