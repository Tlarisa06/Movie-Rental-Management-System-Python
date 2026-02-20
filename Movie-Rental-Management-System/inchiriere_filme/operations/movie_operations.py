from inchiriere_filme.domain.movie_domain import Movie


class MovieOperations:
    def __init__(self):
        self.__all_movies = []

    def delete_movies(self):
        self.__all_movies.clear()

    def find_movie_by_id(self, movie_id):
        for movie in self.__all_movies:
            if movie.get_movie_id() == movie_id:
                return movie
        return None

    def add_movie(self, movie_id, titlu, gen):
        if self.find_movie_by_id(movie_id) is not None:
            raise ValueError

        movie = Movie(movie_id, titlu, gen)
        self.__all_movies.append(movie)

    def afisare_filme_titlu_mic(self, movie1_id):
        for movie in self.__all_movies:
            if movie.get_movie_id() <= movie1_id:
                print(movie)

    def get_movies(self):
        return self.__all_movies