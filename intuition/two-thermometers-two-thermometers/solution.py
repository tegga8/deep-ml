from collections import defaultdict
def best_guess(readings, wobbles):
    # readings: what each thermometer says, in degrees
    # wobbles: how much each one typically misses by
    # return one best estimate of the temperature
    
    s = 0
    std_sum = 0
    for m, w in zip(readings, wobbles):
        net = w**2
        s+=m/net
        std_sum+=1/net
    return s/std_sum
    


    



    

