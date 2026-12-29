import math
import numpy as np
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    A = np.array(a)
    B = np.array(b)
    net = A-B 
    return np.linalg.norm(net)
