import numpy as np 
def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    t = np.array(taste)
    scores = []
    for r in movies:
        cur = np.array(r)
        scores.append(cur@t)
    return scores

