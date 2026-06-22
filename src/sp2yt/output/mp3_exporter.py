import re
from pathlib import Path

from sp2yt.output.metadata_writer import MetadataWriter
from sp2yt.output.models import PlaylistMatch
from sp2yt.youtube.service import YoutubeService


def sanitize_filename(value: str) -> str:
    return re.sub(r'[<>:"/\\|?*]', "_", value)


class Mp3Exporter:
    def __init__(
        self, youtube_service: YoutubeService, metadata_writer: MetadataWriter
    ) -> None:
        self._youtube_service = youtube_service
        self._metadata_writer = metadata_writer

    def export(self, playlist_match: PlaylistMatch, path: Path) -> None:
        target_folder = path / playlist_match.playlist.id
        target_folder.mkdir(parents=True, exist_ok=True)

        for match in playlist_match.matches:
            filename = sanitize_filename(match.track.name)

            mp3_path = self._youtube_service.download_audio(
                video=match.video, output_path=target_folder / filename
            )

            self._metadata_writer.write(mp3_path=mp3_path, match=match)
