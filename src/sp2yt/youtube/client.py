from typing import Any, cast

from yt_dlp import YoutubeDL

from .types import YoutubeSearchResponse


class YoutubeClient:
    def __init__(self) -> None:
        self._options: Any = {
            "quiet": True,
            "no_warnings": True,
        }

    def search(self, query: str, limit: int = 5) -> YoutubeSearchResponse:
        with YoutubeDL(self._options) as ydl:
            result = ydl.extract_info(
                f"ytsearch{limit}:{query}",
                download=False,
            )

        return cast(
            YoutubeSearchResponse,
            result,
        )
