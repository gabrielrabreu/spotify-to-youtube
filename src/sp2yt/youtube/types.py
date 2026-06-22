from typing import NotRequired, TypedDict


class YoutubeVideoResponse(TypedDict):
    id: str
    title: str
    channel: str
    thumbnail: NotRequired[str]


class YoutubeSearchResponse(TypedDict):
    entries: list[YoutubeVideoResponse]
