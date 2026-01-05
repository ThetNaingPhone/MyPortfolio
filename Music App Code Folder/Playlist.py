import random

class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    # Add a song to the playlist
    def add_song(self, song):
        self.songs.append(song)

    # Remove a song from the playlist
    def remove_song(self, song_name):
        # loop to find and remove a song
        for song in self.songs:
            if song.name.lower() == song_name.lower():
                self.songs.remove(song)
                return True
        return False

    # Sort the songs in the playlist
    def sort_songs(self):
        # x is each song object in the list and we sort by song name in lowercase
        self.songs.sort(key=lambda x: x.name.lower())

    # Shuffle the songs in the playlist
    def shuffle_songs(self):
        random.shuffle(self.songs)