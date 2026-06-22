from typing import TypedDict


class YoutubeVideoResponse(TypedDict):
    id: str
    title: str
    channel: str


class YoutubeSearchResponse(TypedDict):
    entries: list[YoutubeVideoResponse]
