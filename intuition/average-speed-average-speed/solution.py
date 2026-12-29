import statistics
def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    return statistics.harmonic_mean(speeds)
