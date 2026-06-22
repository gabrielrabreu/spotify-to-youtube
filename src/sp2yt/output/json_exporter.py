import json
from pathlib import Path

from .models import PlaylistMatch


class JsonExporter:
    def export(self, playlist_match: PlaylistMatch, path: Path) -> None:
        data = {
            "playlist": {
                "id": playlist_match.playlist.id,
                "name": playlist_match.playlist.name,
                "description": playlist_match.playlist.description,
                "owner": playlist_match.playlist.owner,
                "total_tracks": playlist_match.playlist.total_tracks,
            },
            "tracks": [],
        }

        for match in playlist_match.matches:
            data["tracks"].append(
                {
                    "spotify": {
                        "id": match.track.id,
                        "name": match.track.name,
                        "artists": match.track.artists,
                        "album": match.track.album,
                        "album_image_url": match.track.album_image_url,
                        "duration_ms": match.track.duration_ms,
                        "isrc": match.track.isrc,
                        "spotify_url": match.track.spotify_url,
                    },
                    "youtube": (
                        {
                            "id": match.video.id,
                            "title": match.video.title,
                            "channel": match.video.channel,
                            "url": match.video.url,
                            "thumbnail_url": match.video.thumbnail_url,
                        }
                        if match.video
                        else None
                    ),
                }
            )

        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
