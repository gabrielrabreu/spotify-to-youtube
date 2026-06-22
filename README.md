# sp2yt

A small command-line tool that matches tracks from a Spotify playlist with YouTube videos. It can show the matches in your terminal, export them to JSON or CSV, or download the audio as tagged MP3 files.

## Features

- Reads public and private Spotify playlists
- Searches YouTube by ISRC first, then by track name and artist
- Exports matches to JSON or CSV
- Downloads audio as MP3 and adds title, artist, album, and cover art metadata

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)
- A Spotify developer app
- [FFmpeg](https://ffmpeg.org/download.html) if you want to export MP3 files

## Setup

Clone the repository and install the dependencies:

```bash
git clone https://github.com/gabrielrabreu/sp2yt.git
cd sp2yt
uv sync
mkdir outputs
```

Create an app in the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard), add `http://127.0.0.1:8080/callback` as a redirect URI, and copy the example environment file:

```bash
cp .env.example .env
```

Then fill in your Spotify credentials:

```env
SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8080/callback
SPOTIFY_SCOPE=playlist-read-private
```

Spotify will open a browser window for authorization the first time you run a command.

## Usage

Pass a Spotify playlist URL to one of the commands below.

Show matches in the terminal:

```bash
uv run sp2yt match "https://open.spotify.com/playlist/PLAYLIST_ID"
```

Export to JSON or CSV:

```bash
uv run sp2yt export-json "https://open.spotify.com/playlist/PLAYLIST_ID"
uv run sp2yt export-csv "https://open.spotify.com/playlist/PLAYLIST_ID"
```

Download matched tracks as MP3 files:

```bash
uv run sp2yt export-mp3 "https://open.spotify.com/playlist/PLAYLIST_ID"
```

Files are saved in `outputs/` by default. Use `--output` to choose another path:

```bash
uv run sp2yt export-json "PLAYLIST_URL" --output playlist.json
uv run sp2yt export-mp3 "PLAYLIST_URL" --output music
```

## Matching notes

The tool uses the first YouTube search result, so a match may occasionally be the wrong version of a song. Check the results before using an export. Tracks without a YouTube match are reported in the terminal and skipped.

## Development

Install the development dependencies and run Ruff:

```bash
uv sync --group dev
uv run ruff check .
uv run ruff format .
```

Contributions are welcome. Open an issue before starting a larger change so the approach can be discussed first.

## Disclaimer

Only download content you have permission to use. You are responsible for following Spotify's and YouTube's terms and the copyright laws that apply to you.

## License

Licensed under the [MIT License](LICENSE).
