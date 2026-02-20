class Console:
    def __init__(self, ClientOperations, MovieOperations):
        self.__client_operations = ClientOperations
        self.__movie_operations = MovieOperations

    def ui_add_client(self):
        try:
            client_id = int(input("Enter client id: "))
            nume = input("Enter nume: ")
            cnp = int(input("Enter CNP: "))
            self.__client_operations.add_client(client_id, nume, cnp)
        except ValueError:
            print("Eroare: ID-ul și CNP-ul clientului trebuie să fie numere!")

    def ui_add_movie(self):
        try:
            movie_id = int(input("Enter movie id: "))
        except ValueError:
            print("Value error")
            return
        titlu = input("Enter titlu: ")
        gen = input("Enter gen: ")
        self.__movie_operations.add_movie(movie_id, titlu, gen)

    def ui_inchiriere_filme(self):
        try:
            movie_id = int(input("Enter movie id: "))
        except ValueError:
            print("Value error")
            return
        try:
            client_id = int(input("Enter client id: "))
        except ValueError:
            print("Value error")
            return
        if self.__client_operations.find_client_by_id(client_id) is not None and self.__movie_operations.find_movie_by_id(movie_id) is not None:
            self.__client_operations.inchiriere_filme(client_id, movie_id)
        else:
            print("ID-uri invalide")
            return

    def afisare_filme_client(self):
        try:
            client_id = int(input("Enter client id: "))
        except ValueError:
            print("Value error")
            return
        lista_id = self.__client_operations.find_client_by_id(client_id).get_filme_inchiriate()
        for movie_id in lista_id:
            print(self.__movie_operations.find_movie_by_id(movie_id))
            print("\n")

    def ui_filme_titlu_mic(self):
        try:
            movie_id = int(input("Enter movie id: "))
        except ValueError:
            print("Value error")
            return
        self.__movie_operations.afisare_filme_titlu_mic(movie_id)

    def afisare_clienti(self):
        print(*self.__client_operations.get_clients())

    def afisare_movie(self):
        print(*self.__movie_operations.get_movies())

    def delete_clienti(self):
        print(*self.__client_operations.delete_clients())

    def delete_movie(self):
        print(*self.__movie_operations.delete_movie())

    def print_options(self):
        print("1:Pentru adaugare film \n"
              "2:Pentru adaugare client\n"
              "3:Pentru afisare filme\n"
              "4:Pentru afisare clienti\n"
              "5:Pentru stergere filme\n"
              "6:Pentru stergere clienti\n"
              "7:Pentru inchiriere filme\n"
              "8:Pentru afisarea filmelor inchiriate de un client\n"
              "9:Pentru afisarea filmelor cu lungimea titlului mai mica decat un alt film"
              "x:Pentru iesire\n")

    def run_menu(self):
        dict_optiuni = {1: self.ui_add_movie, 2: self.ui_add_client, 3:self.afisare_movie,
        4:self.afisare_clienti, 5: self.delete_movie, 6: self.delete_clienti, 7: self.ui_inchiriere_filme,
        8:self.afisare_filme_client, 9: self.ui_filme_titlu_mic}
        while True:
            self.print_options()
            optiune = input("Optiune= ")
            if optiune == "x":
                break
            try:
                optiune = int(optiune)
                dict_optiuni[optiune]()
            except ValueError:
                print("Value error")
            except KeyError:
                print("Invalid input")