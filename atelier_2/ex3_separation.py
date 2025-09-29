def separer(lst:list)->list:
    """
    Sépare les éléments positifs et négatifs d'une liste.
    lst: une liste non triée
    return: une liste avec les éléments négatifs suivis des éléments positifs
    """
    lsep = []
    i = 0
    for el in lst:
        if el < 0:
            i += 1
            lsep = [el] + lsep
        elif el == 0:
            val = lsep[i]
            lsep[i] = el
            lsep.append(val)
            i += 1
        else:
            lsep.append(el)
    return lsep

l1 = [4, -7, 0, 63, -12, 0, 12]

print(separer(l1))