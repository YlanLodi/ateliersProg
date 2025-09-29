#Ex conversion perso
unite_ordre = ['t', 'q', '', 'kg', 'hg', 'dg', 'g', 'dg', 'ct', 'mg']

def conversion(poids:float, unite_1:str, unite_2:str)->float:
    """
    FOnction qui converti un poids selon les unités
    poids: float - le poids initial
    unite_1: str - L'unité de base
    unite_2: str - l'unité visée pour convertion
    return: float - le poids transformé
    """
    res = 0

    if (unite_1 not in unite_ordre or unite_2 not in unite_ordre or unite_1 != '' or unite_2 != ''):
        raise ValueError ("une des unités est erronée")
    
    if(unite_1 == unite_2):
        res = poids

    else:
        index_unite_1 = unite_ordre.index(unite_1)
        index_unite_2 = unite_ordre.index(unite_2)
        step = abs(index_unite_1 - index_unite_2)
        if (index_unite_1 > index_unite_2):
            res = poids / (10 ** step)
        elif (index_unite_1 < index_unite_2):
            res = poids * (10 ** step)
    return res

#Ex 5 IA
def conversionIA(poids: float, unite_1: str, unite_2: str) -> float:
    """
    Convertit un poids d'une unité à une autre.
    Args:
        poids: valeur à convertir (accepte float ou int)
        unite_1: unité de départ (ex: 'kg')
        unite_2: unité d'arrivée (ex: 'g')
    Returns:
        Le poids converti dans l'unité demandée.
    Raises:
        ValueError: si une des unités est inconnue.
    """
    unite = {
        't': 100000,
        'q': 10000,
        'kg': 1000,
        'hg': 100,
        'dag': 10,
        'g': 1,
        'dg': 0.1,
        'cg': 0.01,
        'mg': 0.001
    }

    if unite_1 not in unite or unite_2 not in unite:
        raise ValueError("Une des unités est erronée")

    return float(poids) * (unite[unite_1] / unite[unite_2])
