from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Track:
    id: str
    name: str
    artists: list[str]
    album: str
    album_image_url: str | None
    duration_ms: int
    isrc: str | None
    spotify_url: str


@dataclass(slots=True, frozen=True)
class Playlist:
    id: str
    name: str
    description: str | None
    owner: str
    total_tracks: int
    tracks: list[Track]
