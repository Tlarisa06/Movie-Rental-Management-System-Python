from inchiriere_filme.domain.movie_domain import Movie


def test_create_movie():
    m = Movie(1, 'aaaaaa', 'zzzzzz')
    assert (m.get_movie_id() == 1)
    assert (m.get_titlu() == 'aaaaaa')
    assert (m.get_gen() == 'zzzzzz')

def test_get_set():
    m = Movie(1, 'aaaaaa', 'zzzzzz')
    m.set_movie_id(2)
    assert (m.get_movie_id() == 2)
    m.set_titlu('aaabbb')
    assert (m.get_titlu() == 'aaabbb')
    m.set_gen('zzzyyy')
    assert (m.get_gen() == 'zzzyyy')

def test_all_movie_domain():
    test_create_movie()
    test_get_set()

if __name__ == '__main__':
    test_all_movie_domain()