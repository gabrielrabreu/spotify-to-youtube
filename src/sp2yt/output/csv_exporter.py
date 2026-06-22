import csv
from pathlib import Path

from .models import PlaylistMatch


class CsvExporter:
    def export(self, playlist_match: PlaylistMatch, path: Path) -> None:
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "spotify_id",
                    "track",
                    "artists",
                    "isrc",
                    "youtube_id",
                    "youtube_title",
                    "youtube_url",
                ],
            )

            writer.writeheader()

            for match in playlist_match.matches:
                writer.writerow(
                    {
                        "spotify_id": match.track.id,
                        "track": match.track.name,
                        "artists": ", ".join(match.track.artists),
                        "isrc": match.track.isrc,
                        "youtube_id": match.video.id if match.video else "",
                        "youtube_title": match.video.title if match.video else "",
                        "youtube_url": match.video.url if match.video else "",
                    }
                )
