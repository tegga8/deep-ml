import numpy as np
def settle(rule, start):
    # rule: 2x2 (a numpy array); next year's pond is rule @ pond, a pond being [tadpoles, frogs]
    # start: this year's [tadpoles, frogs] (a numpy array)
    # return mix, growth: the [tadpole share, frog share] it settles on (adding to 1), and its growth per year
    s = np.array(start)
    r = np.array(rule, dtype = float)
    evals, evecs = np.linalg.eig(r)
    idx = int(np.argmax(np.abs(evals)))
    growth = float(np.real(evals[idx]))

    evec = np.real(evecs[:, idx])
    mix = evec / np.sum(evec)
    return mix, growth