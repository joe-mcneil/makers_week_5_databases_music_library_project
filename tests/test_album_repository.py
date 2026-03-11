from lib.album_repository import AlbumRepository
from lib.album import Album

"""
When we create an AlbumRepository, it exists.
"""
def test_album_repository_creates_itself(db_connection):
    album_shelf = AlbumRepository(db_connection)
    assert isinstance(album_shelf, AlbumRepository)

"""
When we call AlbumRepository#all
We get a list of all the Album objects.
"""
def test_get_all_albums(db_connection):
    db_connection.seed("seeds/music_library.sql")  # Seed our database with some test data
    albums_shelf = AlbumRepository(db_connection)  # Create a new AlbumRepository

    albums = albums_shelf.all()  # Get all the albums

    # Assert on the results
    assert albums == [
        Album(1, 'Doolittle', 1989, 1),
        Album(2,'Surfer Rosa', 1988, 1 ),
        Album(3, 'Waterloo', 1974, 2),
        Album(4, 'Super Trouper', 1980, 2),
        Album(5, 'Bossanova', 1990, 1),
        Album(6, 'Lover', 2019, 3),
        Album(7, 'Folklore', 2020, 3),
        Album(8, 'I Put a Spell on You', 1965, 4),
        Album(9, 'Baltimore', 1978, 4),
        Album(10, 'Here Comes the Sun', 1971, 4),
        Album(11, 'Fodder on My Wings', 1982, 4),
        Album(12, 'Ring Ring', 1973, 2),
    ]

"""
When we call AlbumRepository#find
We get an Album object corresponding to the ID we've passed in.
"""

def test_find_album_with_id(db_connection):
    db_connection.seed("seeds/music_library.sql")
    albums_shelf = AlbumRepository(db_connection)
    album = albums_shelf.find(1)

    assert album == Album(1, 'Doolittle', 1989, 1)

"""
When we call AlbumRepository#create
We get a new record in the database.
"""
def test_create_record(db_connection):
    db_connection.seed("seeds/music_library.sql")
    repository = AlbumRepository(db_connection)

    repository.create(Album(None, "Abbey Road", 1969, 5))

    result = repository.find(13)
    assert result == Album(13, "Abbey Road", 1969, 5)


"""
When we call ArtistRepository#delete
We remove a record from the database.
"""
def test_delete_record(db_connection):
    db_connection.seed("seeds/music_library.sql")
    repository = AlbumRepository(db_connection)
    repository.delete(3) # Apologies to Taylor Swift fans

    result = repository.all()
    assert result == [
    Album(1, 'Doolittle', 1989, 1),
    Album(2, 'Surfer Rosa', 1988, 1),
    Album(4, 'Super Trouper', 1980, 2),
    Album(5, 'Bossanova', 1990, 1),
    Album(6, 'Lover', 2019, 3),
    Album(7, 'Folklore', 2020, 3),
    Album(8, 'I Put a Spell on You', 1965, 4),
    Album(9, 'Baltimore', 1978, 4),
    Album(10, 'Here Comes the Sun', 1971, 4),
    Album(11, 'Fodder on My Wings', 1982, 4),
    Album(12, 'Ring Ring', 1973, 2),
    ]
