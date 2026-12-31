import math

def sigmoid(x):
    return 1/(1 + math.exp(-x))

def about(times, page_length, average_length, enough):
    # times: how often the word appears on the page
    # page_length: words on this page, average_length: words on an average page
    # enough: after about this many mentions (on an average page) more barely matter
    # return 0 to 1: how much the page is about the word
    return times / (times + enough*(page_length/average_length))