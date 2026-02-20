from inchiriere_filme.domain.test_client_domain import  test_all_client_domain
from inchiriere_filme.domain.test_movie_domain import test_all_movie_domain
from inchiriere_filme.operations.client_operations import ClientOperations
from inchiriere_filme.operations.movie_operations import MovieOperations
from inchiriere_filme.operations.test_client_operations import test_all_client_operations
from inchiriere_filme.operations.test_movie_operations import test_all_movie_operations
from inchiriere_filme.ui.console import Console


def test_all():
    test_all_client_domain()
    test_all_movie_domain()
    test_all_client_operations()
    test_all_movie_operations()



def main():
    print("hello")

    test_all()
    client_operations = ClientOperations()
    movie_operations = MovieOperations()
    console = Console(client_operations, movie_operations)
    console.run_menu()

    print("bye")


main()