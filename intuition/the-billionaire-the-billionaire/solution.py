import statistics

def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    mx = max(salaries)
    
    return statistics.median(salaries)
 
