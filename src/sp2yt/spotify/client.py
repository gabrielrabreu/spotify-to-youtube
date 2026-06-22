from typing import cast

from spotipy import Spotify

from .types import SpotifyPlaylistResponse


class SpotifyClient:
    def __init__(self, spotify: Spotify) -> None:
        self._spotify = spotify

    def get_playlist(self, playlist_id: str) -> SpotifyPlaylistResponse:
        playlist = cast(
            SpotifyPlaylistResponse,
            self._spotify.playlist(
                playlist_id,
            ),
        )

        items = playlist["items"]["items"]

        next_page = playlist["items"]["next"]

        while next_page:
            page = self._spotify.next(
                {
                    "next": next_page,
                }
            )

            items.extend(page["items"])

            next_page = page["next"]

        playlist["items"]["items"] = items

        return playlist
