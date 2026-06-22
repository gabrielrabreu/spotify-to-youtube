from urllib.parse import urlparse

from .client import SpotifyClient
from .models import Playlist, Track


class SpotifyService:
    def __init__(self, client: SpotifyClient) -> None:
        self._client = client

    def get_playlist(self, playlist_url: str) -> Playlist:
        playlist_id = self._extract_playlist_id(playlist_url)

        data = self._client.get_playlist(playlist_id)

        tracks: list[Track] = []

        for entry in data["items"]["items"]:
            track_data = entry["item"]

            if track_data is None:
                continue

            album_images = track_data["album"].get("images", [])

            tracks.append(
                Track(
                    id=track_data["id"],
                    name=track_data["name"],
                    artists=[artist["name"] for artist in track_data["artists"]],
                    album=track_data["album"]["name"],
                    album_image_url=(album_images[0]["url"] if album_images else None),
                    duration_ms=track_data["duration_ms"],
                    isrc=track_data.get(
                        "external_ids",
                        {},
                    ).get("isrc"),
                    spotify_url=track_data["external_urls"]["spotify"],
                )
            )

        return Playlist(
            id=data["id"],
            name=data["name"],
            description=data["description"],
            owner=data["owner"]["display_name"],
            total_tracks=data["items"]["total"],
            tracks=tracks,
        )

    @staticmethod
    def _extract_playlist_id(playlist_url: str) -> str:
        path = urlparse(playlist_url).path

        return path.split("/")[-1]
