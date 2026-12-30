def overlap(likes_a, likes_b):
    # likes_a, likes_b: what each person is into, e.g. ["chess", "jazz"]
    # return how much their interests overlap: 0 = nothing, 1 = identical
    a = set(likes_a)
    b = set(likes_b)
    olap = len(a & b)
    union = len(a | b)
    return olap/union

