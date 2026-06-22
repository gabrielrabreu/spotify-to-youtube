from typing import NotRequired, TypedDict


class SpotifyArtistResponse(TypedDict):
    id: str
    name: str


class SpotifyAlbumResponse(TypedDict):
    id: str
    name: str


class SpotifyExternalIdsResponse(TypedDict):
    isrc: NotRequired[str]


class SpotifyTrackResponse(TypedDict):
    id: str
    name: str
    duration_ms: int
    artists: list[SpotifyArtistResponse]
    album: SpotifyAlbumResponse
    external_ids: NotRequired[SpotifyExternalIdsResponse]


class SpotifyPlaylistEntryResponse(TypedDict):
    item: SpotifyTrackResponse | None


class SpotifyPlaylistItemsResponse(TypedDict):
    total: int
    items: list[SpotifyPlaylistEntryResponse]


class SpotifyPlaylistOwnerResponse(TypedDict):
    display_name: str


class SpotifyPlaylistResponse(TypedDict):
    id: str
    name: str
    description: str | None
    owner: SpotifyPlaylistOwnerResponse
    items: SpotifyPlaylistItemsResponse
