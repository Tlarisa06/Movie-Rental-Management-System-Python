from inchiriere_filme.domain.client_domain import Client


def test_create_client():
    c = Client(1, 'aaaaaa', 50)
    assert (c.get_client_id() == 1)
    assert (c.get_nume() == 'aaaaaa')
    assert (c.get_cnp() == 50)

def test_get_set():
    c = Client(1, 'aaaaaa', 50)
    c.set_client_id(2)
    assert (c.get_client_id() == 2)
    c.set_nume('aaabbb')
    assert (c.get_nume() == 'aaabbb')
    c.set_cnp(60)
    assert (c.get_cnp() == 60)

def test_all_client_domain():
    test_create_client()
    test_get_set()

if __name__ == '__main__':
    test_all_client_domain()