import math as m
def get_distance(xa: float, ya: float, za: float, xb: float, yb: float, zb: float)-> float:
    return m.sqrt((xb - xa)**2 + (yb - ya)**2 + (zb - za)**2)

