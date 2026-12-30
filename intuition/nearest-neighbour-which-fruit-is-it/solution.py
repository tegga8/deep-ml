import numpy as np 
def classify(point, known_points, labels):
    # point: a new fruit, [size, redness]
    # known_points: fruits you already know, one [size, redness] each
    # labels: their names, e.g. "apple"
    # return the label of the known fruit it's most like
    ans = 0
    s = float('inf')
    p = np.array(point)
    for i in range(len(known_points)):
        cs = np.linalg.norm(p - known_points[i])
        if cs<s:
            s = cs
            ans = i
    return labels[ans]

