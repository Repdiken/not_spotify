# 🎶 Local Music Player

## 📌 Overview

This repository contains a **desktop music player application** developed using **PyQt / PySide6** as the final project for the *User Interface Programming* course under Professor [Deniz Dahman](https://www.linkedin.com/in/denizdahman/)

The goal of this project is to design and implement a **multi-page graphical user interface** that allows users to manage and play music stored locally on their system.  
The application focuses on clean UI structure, event-driven programming, and proper separation of concerns between logic and presentation.

The app is inspired by modern music players and provides a simplified, offline alternative for organizing and listening to personal music collections.

---

## Features

- Load songs from a local directory
- Display a list of available songs
- Play, pause, and navigate between songs
- Create and manage a custom playlist
- Add/Remove songs to the playlist with a single click
- Persistent playlist storage using a JSON file
- Two-page UI navigation (Home & Playlist pages)
- Shared audio player across the entire application

---

## 🎯 Research Problem

Managing music files locally can become disorganized and inconvenient, especially without a dedicated interface to group songs into playlists.

**The problem addressed in this project is:**

> How can users efficiently manage and play their locally stored music while creating and maintaining playlists through a simple and intuitive graphical interface?

This project solves the problem by:
- Providing a centralized UI for browsing local songs
- Allowing playlist creation without relying on online services
- Ensuring smooth navigation between different UI sections
- Maintaining persistent user data across sessions

---

## 🛠️ Technologies Used

- Python
- PySide6 / PyQt
- Qt Multimedia
- Mutagen Python library for album covers
- JSON for local data persistence

---
## ⚠️ Note

- To use this player, create a folder named data/songs/ in the project root and place your mp3 files there. The player will automatically detect them on startup.
- This is a learning project built for educational purposes.
