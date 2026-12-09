import math
def distance(a, b):
    if len(a) != len(b):
        raise ValueError("Both points must have the same number of coordinates.")

    return math.sqrt(sum((x - y)**2 for x, y in zip(a, b)))
