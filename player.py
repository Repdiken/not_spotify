from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import QUrl, QObject, Signal

class AudioPlayer(QObject):
    state_changed = Signal(bool)  # True if playing, False if paused
    song_changed = Signal(str)    # Path of the current song

    def __init__(self):
        super().__init__()
        self.player = QMediaPlayer()
        self.audio = QAudioOutput()
        self.player.setAudioOutput(self.audio)

        self.queue = []
        self.index = -1 # -1 because no song selected at first

        self.player.playbackStateChanged.connect(self._on_state_changed)
        
    def _on_state_changed(self, state): 
        is_playing = (state == QMediaPlayer.PlaybackState.PlayingState)
        self.state_changed.emit(is_playing)

    def set_queue(self, songs, start_index=0):
        self.queue = songs
        self.index = start_index
        self.play_current()

    def play_current(self):
        if 0 <= self.index < len(self.queue):
            song_path = self.queue[self.index]
            self.player.setSource(QUrl.fromLocalFile(song_path))
            self.player.play()
            self.song_changed.emit(song_path)

    def toggle_playback(self):
        state = self.player.playbackState()
        if state == QMediaPlayer.PlaybackState.PlayingState:
            self.player.pause()
        elif state == QMediaPlayer.PlaybackState.PausedState:
            self.player.play()
        else:
            self.play_current()

    def next(self):
        if self.index < len(self.queue) - 1:
            self.index += 1
            self.play_current()

    def previous(self):
        if self.index > 0:
            self.index -= 1
            self.play_current()