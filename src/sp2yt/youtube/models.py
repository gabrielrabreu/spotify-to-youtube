from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Video:
    id: str
    title: str
    channel: str
    url: str
    thumbnail_url: str | None
