from inchiriere_filme.operations.movie_operations import MovieOperations


def test_add_movie():
    movie_operations = MovieOperations()
    movie_operations.add_movie(1, 'aaa', 'zzz')
    assert len(movie_operations.get_movies()) == 1
    m = movie_operations.get_movies()[0]
    assert m.get_titlu() == 'aaa'
    assert m.get_movie_id() == 1
    assert m.get_gen() == 'zzz'
    try:
        movie_operations.add_movie(1, 'bbb', 'yyy')
        assert False
    except ValueError:
        assert True


if __name__ == '__main__':
    test_add_movie()


def test_all_movie_operations():
    test_add_movie()
