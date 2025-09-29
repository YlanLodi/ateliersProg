def position_2(lst: list,elt: int):
    res = -1
    i = 0
    for i in range (len(lst) -1):
        if lst[i] > elt:
            res = i
    return res

def position_2(lst: list,elt: int):
    res = -1
    i = 0
    while i < len(lst):
        if lst[i] == elt:
            res = i
    return res

def nb_occurrences(lst,e):
    res = 0
    for el in lst:
        if el == e:
            res += 1
    return res