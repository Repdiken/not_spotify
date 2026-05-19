from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QListWidget,
    QPushButton, QHBoxLayout, QLabel, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QImage
from pathlib import Path

from models import get_cover_art


class HomePage(QWidget):
    def __init__(self, songs, playlist, player, go_to_playlist):
        super().__init__()
        self.songs = songs
        self.playlist = playlist
        self.player = player

        # Theme
        self.setStyleSheet("""
            QWidget { background-color: #121212; color: #FFFFFF; font-family: Arial, sans-serif; }
            QListWidget { background-color: #1E1E1E; border: none; border-radius: 8px; padding: 10px; font-size: 14px;}
            QListWidget::item { padding: 10px; border-radius: 4px; }
            QListWidget::item:hover { background-color: #2A2A2A; }
            QListWidget::item:selected { background-color: #333333; color: #1DB954; font-weight: bold; }
            QPushButton { font-weight: bold; }
            
            /* Specific Button Styles */
            QPushButton#mainBtn { background-color: #1DB954; border-radius: 15px; padding: 8px 15px; color: black; }
            QPushButton#mainBtn:hover { background-color: #1ed760; }
            
            QPushButton#ctrlBtn { background-color: transparent; color: #B3B3B3; font-size: 20px; border-radius: 0px; }
            QPushButton#ctrlBtn:hover { color: #FFFFFF; }
            
            QPushButton#playBtn { background-color: transparent; color: white; border: none; font-size: 24px; }
            QPushButton#playBtn:hover { color: #1DB954; transform: scale(1.1); }
        """)

        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)

        # Top bar
        top_bar = QHBoxLayout()
        title = QLabel("Trending Songs")
        title.setStyleSheet("font-size: 24px; font-weight: bold;")
        open_playlist = QPushButton("Open Playlist")
        open_playlist.setObjectName("mainBtn")
        open_playlist.clicked.connect(go_to_playlist)
        
        top_bar.addWidget(title)
        top_bar.addStretch()
        top_bar.addWidget(open_playlist)

        # Trending songs list
        self.trending = QListWidget()
        for s in songs:
            self.trending.addItem(s.title)
        self.trending.itemDoubleClicked.connect(self.play_song)

        # Now Playing Frame
        now_playing_frame = QFrame()
        now_playing_frame.setStyleSheet("background-color: #181818; border-radius: 10px;")
        np_layout = QHBoxLayout(now_playing_frame)

        self.cover_label = QLabel()
        self.cover_label.setFixedSize(60, 60)
        self.cover_label.setStyleSheet("background-color: #282828; border-radius: 5px;")
        self.cover_label.setScaledContents(True)

        song_info_layout = QVBoxLayout()
        self.title_label = QLabel("No song playing")
        self.title_label.setStyleSheet("font-size: 14px; font-weight: bold; color: white;")
        song_info_layout.addWidget(self.title_label)
        song_info_layout.setAlignment(Qt.AlignVCenter)

        add_btn = QPushButton("➕")
        add_btn.setObjectName("ctrlBtn")
        add_btn.setToolTip("Add to Playlist")
        add_btn.clicked.connect(self.add_to_playlist)

        np_layout.addWidget(self.cover_label)
        np_layout.addLayout(song_info_layout)
        np_layout.addStretch()
        np_layout.addWidget(add_btn)

        # Player controls
        controls = QHBoxLayout()
        controls.setAlignment(Qt.AlignCenter)
        controls.setSpacing(25)

        prev_btn = QPushButton("⏮")
        prev_btn.setObjectName("ctrlBtn")
        
        self.play_btn = QPushButton("▶️")
        self.play_btn.setObjectName("playBtn")
        self.play_btn.setFixedSize(50, 50)
        
        next_btn = QPushButton("⏭")
        next_btn.setObjectName("ctrlBtn")

        prev_btn.clicked.connect(player.previous)
        self.play_btn.clicked.connect(player.toggle_playback)
        next_btn.clicked.connect(player.next)

        controls.addWidget(prev_btn)
        controls.addWidget(self.play_btn)
        controls.addWidget(next_btn)

        # Add everything to main layout
        layout.addLayout(top_bar)
        layout.addWidget(self.trending)
        layout.addWidget(now_playing_frame)
        layout.addLayout(controls)

        # Connect audio player signals to UI updates
        self.player.song_changed.connect(self.update_now_playing)
        self.player.state_changed.connect(self.update_play_state)

    def play_song(self, item):
        index = self.trending.currentRow()
        paths = [s.path.as_posix() for s in self.songs]
        self.player.set_queue(paths, index)

    def add_to_playlist(self):
        index = self.trending.currentRow()
        if index >= 0:
            self.playlist.add_song(self.songs[index])

    def update_now_playing(self, song_path):
        # Update Title
        path = Path(song_path)
        self.title_label.setText(path.stem)
        
        # Extract and Update Cover Art
        cover_data = get_cover_art(song_path)
        if cover_data:
            img = QImage.fromData(cover_data)
            pixmap = QPixmap.fromImage(img)
            self.cover_label.setPixmap(pixmap)
        else:
            self.cover_label.clear()
            self.cover_label.setText("🎵")
            self.cover_label.setAlignment(Qt.AlignCenter)

    def update_play_state(self, is_playing):
        # Toggle icon based on whether it is playing or paused
        if is_playing:
            self.play_btn.setText("⏸")
        else:
            self.play_btn.setText("▶️")