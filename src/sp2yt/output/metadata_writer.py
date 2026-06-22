from pathlib import Path

import requests
from mutagen.id3 import APIC, ID3, TALB, TIT2, TPE1, ID3NoHeaderError

from sp2yt.output.models import TrackMatch


class MetadataWriter:
    def __init__(self):
        self._cover_cache: dict[str, tuple[bytes, str]] = {}

    def write(self, mp3_path: Path, match: TrackMatch) -> None:
        try:
            tags = ID3(str(mp3_path))
        except ID3NoHeaderError:
            tags = ID3()

        tags.delall("TIT2")
        tags.delall("TPE1")
        tags.delall("TALB")
        tags.delall("APIC")

        tags.add(TIT2(encoding=3, text=match.track.name))
        tags.add(TPE1(encoding=3, text=list(match.track.artists)))
        tags.add(TALB(encoding=3, text=match.track.album))

        if match.track.album_image_url:
            image_data, mime_type = self._get_cover(match.track.album_image_url)

            tags.add(
                APIC(encoding=3, mime=mime_type, type=3, desc="Cover", data=image_data)
            )

        tags.save(str(mp3_path))

    def _get_cover(self, url: str) -> tuple[bytes, str]:
        if url not in self._cover_cache:
            response = requests.get(url, timeout=30)
            response.raise_for_status()

            self._cover_cache[url] = (
                response.content,
                response.headers.get("Content-Type", "image/jpeg"),
            )

        return self._cover_cache[url]
