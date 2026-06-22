from typing import cast

from spotipy import Spotify

from .types import SpotifyPlaylistResponse


class SpotifyClient:
    def __init__(self, spotify: Spotify) -> None:
        self._spotify = spotify

    def get_playlist(self, playlist_id: str) -> SpotifyPlaylistResponse:
        result = self._spotify.playlist(playlist_id)

        return cast(SpotifyPlaylistResponse, result)
