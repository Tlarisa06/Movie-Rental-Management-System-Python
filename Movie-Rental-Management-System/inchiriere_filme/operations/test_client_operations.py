from inchiriere_filme.operations.client_operations import ClientOperations


def test_add_client():
    client_operations = ClientOperations()
    client_operations.add_client(1, 'aaa', 50)
    assert len(client_operations.get_clients()) == 1
    c = client_operations.get_clients()[0]
    assert c.get_nume() == 'aaa'
    assert c.get_client_id() == 1
    assert c.get_cnp() == 50
    try:
        client_operations.add_client(1, 'bbb', 50)
        assert False
    except ValueError:
        assert True


if __name__ == '__main__':
    test_add_client()


def test_all_client_operations():
    test_add_client()
