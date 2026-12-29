import statistics

def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    std_dev = statistics.pstdev(class_scores)
    mean = statistics.mean(class_scores)
    return (score - mean)/std_dev
