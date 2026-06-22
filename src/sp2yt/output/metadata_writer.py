from pathlib import Path

from mutagen.easyid3 import EasyID3

from sp2yt.output.models import TrackMatch


class MetadataWriter:
    def write(self, mp3_path: Path, match: TrackMatch) -> None:
        tags = EasyID3(str(mp3_path))

        tags["title"] = match.track.name
        tags["artist"] = match.track.artists
        tags["album"] = match.track.album

        tags.save()
