def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    result = []
    for movie in movies:
        score = sum(x*y for x,y in zip(movie,taste))
        result.append(score)
    return result
