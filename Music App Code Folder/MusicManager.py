# from Playlist import Playlist
# from Song import Song

# class MusicManager:
#     """High-level manager for playlists and file operations."""
    
#     def __init__(self):
#         """Initializes the manager with an empty list of playlists."""
#         self.playlists = []

#     def download_playlist(self, filename):
#         """
#         Requirement: Download a playlist from a given file.
#         Reads the file and reconstructs Playlist and Song objects.
#         """
#         try:
#             with open(filename, 'r') as f:
#                 for line in f:
#                     if ":" in line:
#                         p_name, songs_raw = line.split(":", 1)
#                         new_pl = Playlist(p_name.strip())
#                         # Basic parser to rebuild Song objects from export format
#                         song_list = songs_raw.split(",")
#                         for s_info in song_list:
#                             if "(" in s_info:
#                                 name = s_info.split("(")[0].strip()
#                                 new_pl.add_song(Song(name, "Unknown", "Unknown"))
#                         self.playlists.append(new_pl)
#             print(f"Successfully downloaded playlists from {filename}.")
#         except FileNotFoundError:
#             print(f"Error: The file '{filename}' was not found.")

#     def find_duplicates(self):
#         """
#         Requirement 6: Identify duplicated song in one or more playlists.
#         Returns a list of playlist names that contain duplicated songs.
#         """
#         song_registry = {} # Maps (name, artist) -> [Playlist Names]
        
#         # Map every song to the playlists it appears in
#         for pl in self.playlists:
#             for s in pl.songs:
#                 key = (s.name.lower(), s.artist.lower())
#                 if key not in song_registry:
#                     song_registry[key] = []
#                 song_registry[key].append(pl.name)

#         # Identify playlists containing songs appearing in >1 list
#         duplicate_playlist_names = set()
#         for pl_names in song_registry.values():
#             if len(pl_names) > 1:
#                 duplicate_playlist_names.update(pl_names)
                
#         return list(duplicate_playlist_names)

#     def export_to_file(self, filename):
#         """Exports all data to a text file in a clear format."""
#         with open(filename, 'w') as f:
#             for pl in self.playlists:
#                 songs_str = ", ".join([str(s) for s in pl.songs])
#                 f.write(f"{pl.name}: {songs_str}\n")

from Playlist import Playlist
from Song import Song

class MusicManager:
    def __init__(self):
        # A simple list to hold playlist objects
        self.playlists = []

    def download_playlist(self, filename):
        """Reads a file and creates playlists and songs."""
        try:
            file = open(filename, 'r')
            for line in file:
                # Check if the line has a colon separating playlist name from songs
                if ":" in line:
                    parts = line.split(":")
                    name = parts[0].strip()
                    
                    # Create the playlist and add it to list
                    new_playlist = Playlist(name)
                    self.playlists.append(new_playlist)
            file.close()
            print("Playlists loaded successfully.")
        except:
            print("Could not find the file.")

    def find_duplicates(self):
        """Finds names of playlists that have the same songs."""
        # This list will store names of playlists with duplicates
        duplicate_playlists = []
        
        # Create a simple dictionary to count songs
        # Key: song name, Value: list of playlist names
        song_map = {}

        for playlist in self.playlists:
            for song in playlist.songs:
                # convert to lowercase for fair comparison
                song_key = song.name.lower()
                
                if song_key not in song_map:
                    song_map[song_key] = []
                
                # Add this playlist name to the list for this song
                song_map[song_key].append(playlist.name)

        # Check which songs appeared in more than one place
        for playlist_list in song_map.values():
            if len(playlist_list) > 1:
                # Add these playlist names to duplicates list
                for name in playlist_list:
                    if name not in duplicate_playlists:
                        duplicate_playlists.append(name)
                
        return duplicate_playlists

    def export_to_file(self, filename):
        """Saves everything to a text file."""
        file = open(filename, 'w')
        for playlist in self.playlists:
            # Write the name and the list of songs
            file.write(playlist.name + ": " + str(playlist.songs) + "\n")
        file.close()
        print("Data saved to file.")