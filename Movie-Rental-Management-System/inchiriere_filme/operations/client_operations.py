from inchiriere_filme.domain.client_domain import Client


class ClientOperations:
    def __init__(self):
        self.__all_clients = []

    def delete_clients(self):
        self.__all_clients.clear()

    def find_client_by_id(self, client_id):
        for client in self.__all_clients:
            if client.get_client_id() == client_id:
                return client
        return None

    def inchiriere_filme(self, client_id, movie_id):
        for client in self.__all_clients:
            if client.get_client_id() == client_id:
                client.add_movie(movie_id)


    def add_client(self, client_id, nume, cnp):
        if self.find_client_by_id(client_id) is not None:
            raise ValueError

        client = Client(client_id, nume, cnp)
        self.__all_clients.append(client)

    def get_clients(self):
        return self.__all_clients
