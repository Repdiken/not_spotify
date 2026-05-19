import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget

from models import load_local_songs, Playlist
from player import AudioPlayer
from pages.home_page import HomePage
from pages.playlist_page import PlaylistPage


app = QApplication(sys.argv)

songs = load_local_songs()
playlist = Playlist()
player = AudioPlayer()

stack = QStackedWidget()

def go_home():
    stack.setCurrentIndex(0)

def go_playlist():
    playlist_page.refresh()
    stack.setCurrentIndex(1)

home = HomePage(songs, playlist, player, go_playlist)
playlist_page = PlaylistPage(playlist, player, go_home)

stack.addWidget(home)
stack.addWidget(playlist_page)

window = QMainWindow()
window.setCentralWidget(stack)
window.resize(500, 600)
window.setWindowTitle("Not Spotify")
window.show()

sys.exit(app.exec())