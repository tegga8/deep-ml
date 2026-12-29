import statistics

def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    m = sum(values)/len(values)
    sqs = sum((m - i)**2 for i in values)
    return (sqs)**0.5/((len(values))**0.5)

