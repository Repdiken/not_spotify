import json
from pathlib import Path

SONGS_DIR = Path("data/songs")
PLAYLIST_FILE = Path("data/playlist.json")

class Song:
    def __init__(self, path):
        self.path = Path(path)
        self.title = self.path.stem

class Playlist:
    def __init__(self):
        self.songs = []
        self.load()

    def add_song(self, song):
        if song.path.as_posix() not in self.songs:
            self.songs.append(song.path.as_posix())
            self.save()

    def remove_song(self, song_path):
        if song_path in self.songs:
            self.songs.remove(song_path)
            self.save()

    def load(self):
        if not PLAYLIST_FILE.exists():
            self.songs = []
            return
        try: # Handle potential JSON errors
            content = PLAYLIST_FILE.read_text(encoding='utf-8').strip()
            self.songs = json.loads(content) if content else []
        except json.JSONDecodeError:
            self.songs = []

    def save(self):
        PLAYLIST_FILE.parent.mkdir(parents=True, exist_ok=True)
        PLAYLIST_FILE.write_text(json.dumps(self.songs, indent=2), encoding='utf-8')

def load_local_songs():
    if not SONGS_DIR.exists():
        SONGS_DIR.mkdir(parents=True, exist_ok=True)
    return [Song(p) for p in SONGS_DIR.glob("*.mp3")] # Only Load MP3 files

def get_cover_art(file_path):
    """Extracts album art from an MP3 file using mutagen."""
    try:
        from mutagen.id3 import ID3
        audio = ID3(file_path)
        for tag in audio.values():
            if tag.FrameID == 'APIC':
                return tag.data
    except Exception:
        pass
    return None