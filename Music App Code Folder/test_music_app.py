import pytest
from Song import Song
from MusicManager import MusicManager
from Playlist import Playlist
from Auth import Auth

@pytest.fixture
def manager():
    mm = MusicManager()
    new_pl = Playlist("Rock Classics")
    mm.playlists.append(new_pl)
    return mm

# TEST 1: Add Song
def test_add_song(manager):
    target_pl = manager.playlists[0]
    target_pl.add_song(Song("Bohemian Rhapsody", "Queen", "Rock"))
    assert len(target_pl.songs) == 1
    assert target_pl.songs[0].name == "Bohemian Rhapsody"

# TEST 2: Remove Song
def test_remove_song(manager):
    target_pl = manager.playlists[0]
    target_pl.add_song(Song("Starman", "Bowie", "Rock"))
    success = target_pl.remove_song("Starman")
    assert success is True
    assert len(target_pl.songs) == 0

# TEST 3: Sort Songs
def test_sort_songs(manager):
    target_pl = manager.playlists[0]
    target_pl.add_song(Song("Zebra", "A", "R"))
    target_pl.add_song(Song("Apple", "B", "R"))
    target_pl.sort_songs()
    assert target_pl.songs[0].name == "Apple"

# TEST 4: Duplicate Identification 
def test_duplicate_identification():
    mm = MusicManager()
    pl1 = Playlist("Gym List")
    pl2 = Playlist("Car List")
    song = Song("Repeat", "Artist", "Genre")
    pl1.add_song(song)
    pl2.add_song(song)
    mm.playlists.extend([pl1, pl2])
    
    dupes = mm.find_duplicates()
    # it will correctly find the strings "Gym List" and "Car List"
    assert "Gym List" in dupes
    assert "Car List" in dupes

# TEST 5: Authentication
def test_authentication_logic(monkeypatch):
    auth = Auth()
    inputs = iter(["user123", "Givemetheykey123"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    assert auth.authenticate() is True