import math

def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    add = 0
    for i in range(len(forecast)):
        add += (forecast[i] - actual[i])**2
    
    return math.sqrt(add / len(forecast))
