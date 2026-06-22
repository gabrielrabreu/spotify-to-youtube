from pathlib import Path

import typer
from rich.console import Console
from rich.progress import track
from rich.table import Table

from sp2yt.output.csv_exporter import CsvExporter
from sp2yt.output.json_exporter import JsonExporter
from sp2yt.output.metadata_writer import MetadataWriter
from sp2yt.output.models import PlaylistMatch, TrackMatch
from sp2yt.output.mp3_exporter import Mp3Exporter
from sp2yt.spotify.auth import create_spotify
from sp2yt.spotify.client import SpotifyClient
from sp2yt.spotify.service import SpotifyService
from sp2yt.youtube.client import YoutubeClient
from sp2yt.youtube.service import YoutubeService

app = typer.Typer()

console = Console()


def build_spotify_service() -> SpotifyService:
    spotify = create_spotify()

    client = SpotifyClient(spotify)

    return SpotifyService(client)


def build_youtube_service() -> YoutubeService:
    client = YoutubeClient()

    return YoutubeService(client)


def create_playlist_match(
    spotify: SpotifyService, youtube: YoutubeService, playlist_url: str
) -> PlaylistMatch:
    playlist = spotify.get_playlist(playlist_url)

    console.print(f"🎵 [bold]{playlist.name}[/bold]")
    console.print(f"👤 {playlist.owner}")
    console.print(f"🎶 {playlist.total_tracks} tracks")
    console.print()

    matches: list[TrackMatch] = []

    for track_item in track(
        playlist.tracks,
        description="Matching YouTube videos...",
    ):
        try:
            video = youtube.find_track(track_item)

            if video is not None:
                matches.append(TrackMatch(track=track_item, video=video))
            else:
                console.print(
                    "[yellow]⚠ Could not find a matching YouTube video[/yellow]\n"
                    f"🎵 [bold]{track_item.name}[/bold]\n"
                    f"🎤 {', '.join(track_item.artists)}\n"
                    f"🆔 ISRC: {track_item.isrc or 'N/A'}"
                )
        except Exception as ex:
            console.print(
                "[red]✗ Failed to process track[/red]\n"
                f"🎵 [bold]{track_item.name}[/bold]\n"
                f"🎤 {', '.join(track_item.artists)}\n"
                f"🆔 ISRC: {track_item.isrc or 'N/A'}\n"
                f"💥 {ex}"
            )

    return PlaylistMatch(playlist=playlist, matches=matches)


@app.command()
def match(url: str) -> None:
    spotify = build_spotify_service()
    youtube = build_youtube_service()

    playlist_match = create_playlist_match(spotify, youtube, url)

    table = Table(title=playlist_match.playlist.name)

    table.add_column("#")
    table.add_column("Track")
    table.add_column("Artists")
    table.add_column("YouTube")

    for index, match in enumerate(playlist_match.matches, start=1):
        table.add_row(
            str(index),
            match.track.name,
            ", ".join(match.track.artists),
            (match.video.url if match.video else "Not found"),
        )

    console.print(table)


@app.command()
def export_json(url: str, output: Path = Path("outputs/playlist.json")) -> None:
    spotify = build_spotify_service()
    youtube = build_youtube_service()

    playlist_match = create_playlist_match(spotify, youtube, url)

    console.print("[cyan]Writing JSON file...[/cyan]")

    JsonExporter().export(playlist_match, output)

    console.print(f"[green]✓[/green] Exported to {output}")


@app.command()
def export_csv(url: str, output: Path = Path("outputs/playlist.csv")) -> None:
    spotify = build_spotify_service()
    youtube = build_youtube_service()

    playlist_match = create_playlist_match(spotify, youtube, url)

    console.print("[cyan]Writing CSV file...[/cyan]")

    CsvExporter().export(playlist_match, output)

    console.print(f"[green]✓[/green] Exported to {output}")


@app.command()
def export_mp3(url: str, output: Path = Path("outputs")) -> None:
    spotify = build_spotify_service()
    youtube = build_youtube_service()

    playlist_match = create_playlist_match(spotify, youtube, url)

    Mp3Exporter(youtube, MetadataWriter()).export(playlist_match, output)


if __name__ == "__main__":
    app()
