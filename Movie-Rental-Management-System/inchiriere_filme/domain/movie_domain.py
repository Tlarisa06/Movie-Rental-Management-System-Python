class Movie:
    def __init__(self, movie_id, titlu, gen):
        self.__movie_id = movie_id
        self.__titlu = titlu
        self.__gen = gen

    def get_movie_id(self):
        return self.__movie_id

    def get_titlu(self):
        return self.__titlu

    def get_gen(self):
        return self.__gen

    def set_movie_id(self, movie_id):
        self.__movie_id = movie_id

    def set_titlu(self, titlu):
        self.__titlu = titlu

    def set_gen(self, gen):
        self.__gen = gen

    def __le__(self, other):
        return len(self.__titlu) <= len(other.get_titlu)

    def __str__(self):
        return f"Movie ID: {self.__movie_id}, Titlu: {self.__titlu}, Gen: {self.__gen}\n"
