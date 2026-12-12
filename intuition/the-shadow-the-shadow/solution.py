import math


def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    # Edge cases: direction is 0 vector
    constant = (direction[0] * arrow[0] + direction[1] * arrow[1])
    numerator =  [direction[0] * constant, direction[1] * constant]
    denominator = direction[0] * direction[0] + direction[1] * direction[1]
    shadow = [(numerator[0] / denominator), (numerator[1] / denominator)]
    factor = 1
    if constant < 0:
        factor = - 1
    return factor * math.sqrt(shadow[0] * shadow[0] + shadow[1] * shadow[1])
