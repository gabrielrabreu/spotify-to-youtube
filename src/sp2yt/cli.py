import typer
from rich.console import Console

from sp2yt.spotify.auth import create_spotify
from sp2yt.spotify.client import SpotifyClient
from sp2yt.spotify.service import SpotifyService

app = typer.Typer()

console = Console()


@app.command()
def playlist(url: str) -> None:
    spotify = create_spotify()

    client = SpotifyClient(spotify)

    service = SpotifyService(client)

    playlist = service.get_playlist(url)

    console.print()
    console.print(f"[bold]{playlist.name}[/bold]")
    console.print(f"Owner: {playlist.owner}")
    console.print(f"Tracks: {playlist.total_tracks}")
    console.print()

    for index, track in enumerate(
        playlist.tracks,
        start=1,
    ):
        artists = ", ".join(track.artists)

        console.print(f"{index:03d}. {track.name} - {artists}")


if __name__ == "__main__":
    app()
