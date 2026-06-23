from pathlib import Path
from typing import Any, cast

from yt_dlp import YoutubeDL

from .types import YoutubeSearchResponse


class YoutubeClient:
    def search(self, query: str, limit: int = 5) -> YoutubeSearchResponse:
        options: Any = {"quiet": True, "no_warnings": True}

        with YoutubeDL(options) as ydl:
            result = ydl.extract_info(
                f"ytsearch{limit}:{query}",
                download=False,
            )

        return cast(
            YoutubeSearchResponse,
            result,
        )

    def download_audio(self, video_url: str, output_path: Path) -> Path:
        options: Any = {
            "quiet": True,
            "no_warnings": True,
            "format": "bestaudio/best",
            "outtmpl": str(output_path.with_suffix(".%(ext)s")),
            "retries": 10,
            "fragment_retries": 10,
            "sleep_interval_requests": 2,
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                }
            ],
        }

        with YoutubeDL(options) as ydl:
            ydl.download([video_url])

        return output_path.with_suffix(".mp3")
