def moyenne_dune_lst(ma_liste : list)-> float:
    """
        Fonction qui détermine la moyenne de la liste passée en paramètre
        ma_liste: list - liste de valeur dont on veut déterminer la valeur
        return : float - la moyenne de la liste
        ValueError: Division par 0
    """
    res = 0
    # Car division par 0 si la liste est vide
    if not ma_liste:
        raise ValueError("La liste est vide")
    for val in ma_liste:
        res += val
    return res/len(ma_liste)

def nb_sup_1 (ma_liste : list , element : int) -> int:
    res = 0
    for i in range (len(ma_liste)):
        if ma_liste[i] > element:
            res += 1
    return res

def nb_sup_2 (ma_liste : list , element : int) -> int:
    res = 0
    for val in ma_liste:
        if val > element:
            res += 1
    return res

def nb_sup_3 (ma_liste : list , element : int) -> int:
    res = 0
    i = 0
    while i < len(ma_liste):
        if ma_liste[i] > element:
            res += 1
    return res

def moy_sup (ma_liste : list,elt : int) -> float :
    lst = []
    for i in range (len(ma_liste)):
        if ma_liste[i] > elt:
            lst += [ma_liste[i]]
    return moyenne_dune_lst(lst)

def val_max(lst : list) -> float :
    res = 0
    for val in lst:
        if val > res:
            res = val
    return res

def ind_max(lst) -> int :
    ind_max = 0
    max = 0
    for i in range (len(lst)):
        if lst[i] > max:
            max = lst[i]
            ind_max = i
    return ind_max