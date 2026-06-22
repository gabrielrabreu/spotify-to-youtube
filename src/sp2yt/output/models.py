from dataclasses import dataclass

from sp2yt.spotify.models import Playlist, Track
from sp2yt.youtube.models import Video


@dataclass(slots=True, frozen=True)
class TrackMatch:
    track: Track
    video: Video | None


@dataclass(slots=True, frozen=True)
class PlaylistMatch:
    playlist: Playlist
    matches: list[TrackMatch]
