from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth

from sp2yt.config.settings import settings


def create_spotify() -> Spotify:
    return Spotify(
        auth_manager=SpotifyOAuth(
            client_id=settings.spotify_client_id,
            client_secret=settings.spotify_client_secret,
            redirect_uri=settings.spotify_redirect_uri,
            scope=settings.spotify_scope,
            open_browser=True,
        )
    )
