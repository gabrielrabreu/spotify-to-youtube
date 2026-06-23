import time
from pathlib import Path

from sp2yt.spotify.models import Track

from .client import YoutubeClient
from .models import Video


class YoutubeService:
    def __init__(self, client: YoutubeClient) -> None:
        self._client = client

    def find_track(self, track: Track) -> Video | None:
        if track.isrc:
            video = self._search(track.isrc)

            if video:
                return video

        query = f"{track.name} {track.artists[0]}"

        return self._search(query)

    def download_audio(self, video: Video, output_path: Path) -> Path:
        for attempt in range(3):
            try:
                return self._client.download_audio(video.url, output_path)
            except Exception:
                if attempt == 2:
                    raise

                time.sleep(5)

        raise RuntimeError()

    def _search(self, query: str) -> Video | None:
        result = self._client.search(query=query, limit=1)

        if not result["entries"]:
            return None

        entry = result["entries"][0]

        return Video(
            id=entry["id"],
            title=entry["title"],
            channel=entry["channel"],
            url=(f"https://youtube.com/watch?v={entry['id']}"),
            thumbnail_url=entry.get("thumbnail"),
        )
