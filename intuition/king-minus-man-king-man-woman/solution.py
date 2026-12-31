import numpy as np

def complete(a, b, c, vectors):
    # "a is to b as c is to ?", e.g. complete("man", "king", "woman", vectors)
    va = np.array(vectors[a], dtype=float)
    vb = np.array(vectors[b], dtype=float)
    vc = np.array(vectors[c], dtype=float)

    vec = vb - va + vc
    vec /= np.linalg.norm(vec)  # normalize target vector to unit length

    ans, mn = None, float("inf")
    for k, val in vectors.items():
        if k in (a, b, c):
            continue
        v = np.array(val, dtype=float)
        v /= np.linalg.norm(v)  # normalize candidate vector to unit length

        dist = np.linalg.norm(v - vec)  # on unit vectors, min Euclidean dist == max cosine similarity
        if dist < mn:
            mn = dist
            ans = k
    return ans
