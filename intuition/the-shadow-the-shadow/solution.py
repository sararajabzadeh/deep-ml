def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    length = sum(x * x for x in direction) ** 0.5

    add = 0
    for i in range(len(arrow)):
        add += arrow[i] * direction[i] / length
    
    return add
