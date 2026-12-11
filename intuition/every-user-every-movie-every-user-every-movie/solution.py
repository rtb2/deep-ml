def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    final = []
    tastes_tansposed = [list(row) for row in zip(*tastes)]
    for movie in movies:
        c = []
        for taste in tastes_tansposed:
            c.append(sum(x*y for x,y in zip(movie,taste)))
        final.append(c)
    return final    

        
