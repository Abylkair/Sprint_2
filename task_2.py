class Movies:
    def __init__(self):
        self.movies = []

    def add_movie(self, movie):
        self.movies.append(movie)

class Comedy (Movies):
    def add_movie(self, movie):
        super().add_movie(movie)
        return f'Комедии: {self.movie}'
    
class Drama (Movies):
    def add_movie(self, movie):
        super().add_movie(movie)
        return f'Драмы: {self.movie}'
    
comedies = Comedy()
dramas = Drama()

print(comedies.add_movie('Большой куш'))
print(dramas.add_movie('Оружейный барон'))