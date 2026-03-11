from lib.album import Album

"""
Artist constructs with an id, name, release year and artist id
"""
def test_album_constructs():
    album = Album(1, "Test Album", 1998, 7)
    assert album.id == 1
    assert album.title == "Test Album"
    assert album.release_year == 1998
    assert album.artist_id == 7

"""
We can format albums to strings nicely
"""
def test_artists_format_nicely():
    album = Album(1, "Test Album", 1998, 7)
    assert str(album) == "Album(1, Test Album, 1998, 7)"

"""
We can compare two identical albums
And have them be equal
"""
def test_artists_are_equal():
    album1 = Album(1, "Test Album", 1998, 7)
    album2 = Album(1, "Test Album", 1998, 7)
    assert album1 == album2
