import csv
from pathlib import Path

from .models import PlaylistMatch


class CsvExporter:
    def export(self, playlist_match: PlaylistMatch, path: Path) -> None:
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(
                [
                    "spotify_id",
                    "track",
                    "artists",
                    "isrc",
                    "youtube_id",
                    "youtube_title",
                    "youtube_url",
                ]
            )

            for match in playlist_match.matches:
                writer.writerow(
                    [
                        match.track.id,
                        match.track.name,
                        ", ".join(match.track.artists),
                        match.track.isrc,
                        (match.video.id if match.video else ""),
                        (match.video.title if match.video else ""),
                        (match.video.url if match.video else ""),
                    ]
                )
