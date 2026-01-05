from Auth import Auth
from MusicManager import MusicManager
from Playlist import Playlist
from Song import Song

def main_menu():
    """Console interface for the Music Playlist Sorter."""
    auth = Auth()
    if not auth.authenticate():
        return # Terminates if login fails or locks

    manager = MusicManager()
    print("\n--- Authenticated: Welcome to the Music Sorter ---")

    while True:
        print("\n0. Download Playlist from File")
        print("1. Add Song to Playlist")
        print("2. Change Song Details")
        print("3. Rename Playlist")
        print("4. Remove Playlist")
        print("5. Remove Song from Playlist")
        print("6. Identify Duplicated Songs")
        print("7. Sort Playlists Ascendingly")
        print("8. Sort Songs in a Playlist")
        print("9. Shuffle Songs")
        print("10. Export Playlists to File")
        print("11. Exit")
        
        choice = input("\nSelect an option (0-11): ")
        
        if choice == '0':
            fname = input("Enter filename: ")
            manager.download_playlist(fname)

        elif choice == '1':
            p_name = input("Playlist Name: ")
            s_name = input("Song Name: ")
            artist = input("Artist: ")
            genre = input("Genre: ")
            
            # Simple loop to find the playlist
            target = None
            for p in manager.playlists:
                if p.name == p_name:
                    target = p
            
            # If not found, create it
            if target == None:
                target = Playlist(p_name)
                manager.playlists.append(target)
            
            target.add_song(Song(s_name, artist, genre))
            print("Song added.")
        
        elif choice == '2':
            p_name = input("Playlist Name: ")
            s_name = input("Song Name to change: ")
            
            # Find playlist using a loop
            target = None
            for p in manager.playlists:
                if p.name == p_name:
                    target = p

            if target:
                for song in target.songs:
                    if song.name == s_name:
                        song.name = input("New Name: ")
                        song.artist = input("New Artist: ")
                        song.genre = input("New Genre: ")
                        print("Updated.")
                        break
            else:
                print("Not found.")

        elif choice == '3':
            old_name = input("Current Name: ")
            new_name = input("New Name: ")
            
            for p in manager.playlists:
                if p.name == old_name:
                    p.name = new_name
                    print("Renamed.")

        elif choice == '4':
            p_name = input("Playlist to remove: ")
            for p in manager.playlists:
                if p.name == p_name:
                    manager.playlists.remove(p)
                    print("Removed.")

        elif choice == '5':
            p_name = input("Playlist Name: ")
            s_name = input("Song to remove: ")
            found = False
            for p in manager.playlists:
                if p.name == p_name:
                    if p.remove_song(s_name):
                        print("Song removed.")
                    else:
                        print("Song not found.")
                    found = True
                    break
            if not found:
                print("Playlist not found.")

        elif choice == '6':
            dupes = manager.find_duplicates()
            print("Playlists with duplicates:", dupes)

        elif choice == '7':
            # Simplified sort
            manager.playlists.sort(key=lambda x: x.name.lower())
            print("Playlists sorted.")

        elif choice == '8':
            p_name = input("Playlist to sort: ")
            for p in manager.playlists:
                if p.name == p_name:
                    p.sort_songs()
                    print("Songs sorted.")

        elif choice == '9':
            p_name = input("Playlist to shuffle: ")
            for p in manager.playlists:
                if p.name == p_name:
                    p.shuffle_songs()
                    print("Shuffled.")

        elif choice == '10':
            manager.export_to_file("playlist_export.txt")

        elif choice == '11':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main_menu()