from PySide6.QtWidgets import QWidget, QVBoxLayout, QListWidget, QPushButton, QHBoxLayout, QLabel


class PlaylistPage(QWidget):
    def __init__(self, playlist, player, go_home):
        super().__init__()
        self.playlist = playlist
        self.player = player

        self.setStyleSheet("""
            QWidget { background-color: #121212; color: #FFFFFF; font-family: Arial, sans-serif; }
            QListWidget { background-color: #1E1E1E; border: none; border-radius: 8px; padding: 10px; font-size: 14px;}
            QListWidget::item { padding: 10px; border-radius: 4px; }
            QListWidget::item:hover { background-color: #2A2A2A; }
            QListWidget::item:selected { background-color: #333333; color: #1DB954; font-weight: bold; }
            
            QPushButton#textBtn { background-color: transparent; border: none; font-size: 16px; font-weight: bold; color: #b3b3b3; }
            QPushButton#textBtn:hover { color: #FFFFFF; }
            QPushButton#removeBtn { color: #ff4d4d; font-weight: bold; font-size: 14px; background: transparent; }
            QPushButton#removeBtn:hover { color: #ff1a1a; }
        """)

        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)

        # Top Bar
        top_bar = QHBoxLayout()
        back = QPushButton("← Back to Home")
        back.setObjectName("textBtn")
        back.clicked.connect(go_home)
        
        title = QLabel("My Playlist")
        title.setStyleSheet("font-size: 24px; font-weight: bold;")
        
        top_bar.addWidget(back)
        top_bar.addStretch()
        top_bar.addWidget(title)

        # List Widget
        self.list = QListWidget()
        self.refresh()
        self.list.itemDoubleClicked.connect(self.play_song)

        # Action bar
        actions = QHBoxLayout()
        remove_btn = QPushButton("Remove Selected")
        remove_btn.setObjectName("removeBtn")
        remove_btn.clicked.connect(self.remove_song)
        actions.addStretch()
        actions.addWidget(remove_btn)

        layout.addLayout(top_bar)
        layout.addWidget(self.list)
        layout.addLayout(actions)

    def refresh(self):
        self.list.clear()
        for s in self.playlist.songs:
            # Show just the name, removing path and extension
            self.list.addItem(s.split("/")[-1].replace(".mp3", ""))

    def play_song(self):
        index = self.list.currentRow()
        self.player.set_queue(self.playlist.songs, index)

    def remove_song(self):
        index = self.list.currentRow()
        if index >= 0:
            song_path = self.playlist.songs[index]
            self.playlist.remove_song(song_path)
            self.refresh()