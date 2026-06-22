import typer
from rich.console import Console
from rich.table import Table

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


@app.command()
def playlist(url: str) -> None:
    spotify = build_spotify_service()

    playlist = spotify.get_playlist(url)

    console.print()
    console.print(f"[bold]{playlist.name}[/bold]")
    console.print(f"Owner: {playlist.owner}")
    console.print(f"Tracks: {playlist.total_tracks}")
    console.print()

    table = Table()

    table.add_column("#")
    table.add_column("Track")
    table.add_column("Artists")

    for index, track in enumerate(playlist.tracks, start=1):
        table.add_row(
            str(index),
            track.name,
            ", ".join(track.artists),
        )

    console.print(table)


@app.command()
def match(url: str) -> None:
    spotify = build_spotify_service()
    youtube = build_youtube_service()

    playlist = spotify.get_playlist(url)

    console.print()
    console.print(f"[bold]Matching playlist:[/bold] {playlist.name}")
    console.print()

    table = Table()

    table.add_column("#")
    table.add_column("Track")
    table.add_column("Artists")
    table.add_column("YouTube")

    for index, track in enumerate(playlist.tracks, start=1):
        video = youtube.find_track(track)

        table.add_row(
            str(index),
            track.name,
            ", ".join(track.artists),
            (video.url if video is not None else "Not found"),
        )

    console.print(table)


if __name__ == "__main__":
    app()
