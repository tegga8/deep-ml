import statistics as stat 
def together(xs, ys):
    # xs, ys: two lists of the same length, e.g. hours studied and test scores
    # return one number: how much they move together
    xs_v = stat.pvariance(xs)
    ys_v = stat.pvariance(ys)
    xs_m = stat.mean(xs)
    ys_m = stat.mean(ys)
    fin = 0
    for i in range(len(xs)):
        fin += (xs[i]-xs_m)*(ys[i]-ys_m)
    return fin/((xs_v*ys_v)**0.5*len(xs))
