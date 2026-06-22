from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from sp2yt.output.csv_exporter import CsvExporter
from sp2yt.output.json_exporter import JsonExporter
from sp2yt.output.models import PlaylistMatch, TrackMatch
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
    playlist_url: str,
) -> PlaylistMatch:
    spotify = build_spotify_service()
    youtube = build_youtube_service()

    playlist = spotify.get_playlist(
        playlist_url,
    )

    matches: list[TrackMatch] = []

    for track in playlist.tracks:
        video = youtube.find_track(track)
        matches.append(TrackMatch(track=track, video=video))

    return PlaylistMatch(
        playlist=playlist,
        matches=matches,
    )


@app.command()
def match(url: str) -> None:
    playlist_match = create_playlist_match(
        url,
    )

    table = Table(
        title=playlist_match.playlist.name,
    )

    table.add_column("#")
    table.add_column("Track")
    table.add_column("Artists")
    table.add_column("YouTube")

    for index, match in enumerate(
        playlist_match.matches,
        start=1,
    ):
        table.add_row(
            str(index),
            match.track.name,
            ", ".join(
                match.track.artists,
            ),
            (match.video.url if match.video else "Not found"),
        )

    console.print(table)


@app.command()
def export_json(url: str, output: Path = Path("playlist.json")) -> None:
    playlist_match = create_playlist_match(
        url,
    )

    JsonExporter().export(
        playlist_match,
        output,
    )

    console.print(f"Exported to {output}")


@app.command()
def export_csv(url: str, output: Path = Path("playlist.csv")) -> None:
    playlist_match = create_playlist_match(
        url,
    )

    CsvExporter().export(
        playlist_match,
        output,
    )

    console.print(f"Exported to {output}")


if __name__ == "__main__":
    app()
