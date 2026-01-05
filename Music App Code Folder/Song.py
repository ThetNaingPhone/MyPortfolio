class Song:
    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

    def __repr__(self):
        return f"{self.name} by {self.artist} ({self.genre})"