from lib.artist_repository import ArtistRepository
from lib.album_repository import AlbumRepository
from lib.database_connection import DatabaseConnection

class Application():
  def __init__(self):
    self._connection = DatabaseConnection()
    self._connection.connect()
    self._connection.seed("seeds/music_library.sql")

  def run(self):
    # Set Up Repositories
    artist_repository = ArtistRepository(self._connection)
    album_repository = AlbumRepository(self._connection)

    # Greet user and ask what they want to do
    print("Welcome to the music library manager!\n"
          "\n What would you like to do?\n"
          "\n 1 - List all albums"
          "\n 2 - List all artists")
    choice = input("Enter your choice: ")
    if choice.strip() == "1":
        albums = album_repository.all()
        print("Here is the list of albums:")
        for album in albums:
            print(f"{album.id}: {album.title} ({album.release_year}), by {artist_repository.find(album.artist_id).name}")
    elif choice.strip() == "2":
        artists = artist_repository.all()
        print("Here is the list of artists:")
        for artist in artists:
            print(f"{artist.id}: {artist.name} ({artist.genre})")
    else:
        print("Sorry, it seems you entered something wrong."
              "\nPlease enter only the digits '1' or '2'.")


if __name__ == '__main__':
    app = Application()
    app.run()
