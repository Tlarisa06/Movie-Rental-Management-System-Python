class Client:
    def __init__(self, client_id, nume, cnp):
        self.__client_id = client_id
        self.__nume = nume
        self.__cnp = cnp
        self.__filme_inchiriate = []

    def add_movie(self, m_id):
        self.__filme_inchiriate.append(m_id)

    def get_filme_inchiriate(self):
        return self.__filme_inchiriate

    def get_client_id(self):
        return self.__client_id

    def get_nume(self):
        return self.__nume

    def get_cnp(self):
        return self.__cnp

    def set_nume(self, nume):
        self.__nume = nume

    def set_cnp(self, cnp):
        self.__cnp = cnp

    def set_client_id(self, client_id):
        self.__client_id = client_id

    def __str__(self):
        return f"Client ID: {self.__client_id}, Nume: {self.__nume}, Cnp: {self.__cnp}\n"

