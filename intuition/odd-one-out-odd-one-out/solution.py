import numpy as np
import statistics

def oddness(value, readings):
    # value: one reading to judge
    # readings: every sensor's reading, value included
    # return how unusual value is (0 = typical)
    readings.remove(value)
    sd = statistics.stdev(readings)
    m = statistics.mean(readings)
    return abs(value - m)/sd

