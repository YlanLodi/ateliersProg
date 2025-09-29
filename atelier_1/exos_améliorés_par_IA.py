# EX 1 : demande d'amélioration
def message_imc(imc: float) -> str:
    if imc < 16.5:
        return "dénutrition ou famine"
    elif imc < 18.5:
        return "maigreur"
    elif imc < 25:
        return "corpulence normale"
    elif imc < 30:
        return "surpoids"
    elif imc < 35:
        return "obésité modérée"
    elif imc < 40:
        return "obésité sévère"
    else:
        return "obésité morbide"

#Ex 4
def conversionBis(poids: float, unite_1: str, unite_2: str) -> float:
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


def calculer_mes_imports(mon_revenu: int) -> int:
    """
    Calcule l'impôt sur le revenu selon le barème progressif.
    """
    impots = 0
    for i in range(len(tranches) - 1, 0, -1):
        if mon_revenu > tranches[i]:
            impots += (mon_revenu - tranches[i]) * taux[i] / 100
            mon_revenu = tranches[i]
    return int(round(impots))