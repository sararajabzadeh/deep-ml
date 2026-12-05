import math
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    add = 0
    for i in range(len(a)):
        add += (a[i] - b[i])**2
    return math.sqrt(add)
