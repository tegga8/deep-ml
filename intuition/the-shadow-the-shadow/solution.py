import numpy as np 
def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    a = np.array(arrow)
    d = np.array(direction)
    return a@d / np.linalg.norm(direction)
