import re
from pathlib import Path

from rich.console import Console
from rich.progress import Progress

from sp2yt.output.metadata_writer import MetadataWriter
from sp2yt.output.models import PlaylistMatch
from sp2yt.youtube.service import YoutubeService

console = Console()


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

        with Progress(console=console) as progress:
            task = progress.add_task(
                "[green]Exporting tracks...",
                total=len(playlist_match.matches),
            )

            for match in playlist_match.matches:
                try:
                    filename = sanitize_filename(match.track.name)

                    mp3_path = self._youtube_service.download_audio(
                        video=match.video, output_path=target_folder / filename
                    )

                    self._metadata_writer.write(mp3_path=mp3_path, match=match)
                except Exception as ex:
                    console.print(
                        "[red]✗ Failed to export track[/red]\n"
                        f"🎵 [bold]{match.track.name}[/bold]\n"
                        f"🎤 {', '.join(match.track.artists)}\n"
                        f"🆔 ISRC: {match.track.isrc or 'N/A'}\n"
                        f"💥 {ex}"
                    )
                finally:
                    progress.advance(task)

        console.print(f"[green]✓[/green] Exported {len(playlist_match.matches)} tracks")
