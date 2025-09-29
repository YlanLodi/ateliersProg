import math as m

def rendu_monnaie(somme:float, billets:dict)->dict:
    """
    Fonction qui détermine la monnaie à rendre selon les billets disponibles
    somme : la somme donnée
    billets : la liste des billets disponibles
    return : le dictionnaire des billets associés à leur nombre
    """
    billets_sorted = dict(sorted(billets.items(), reverse = True))
    i = 0
    figure = list(billets_sorted.keys())
    nombre = list(billets_sorted.values())
    billets_rendus = {}

    while somme > 0 and i < len(figure):
        nb_opt = m.floor(somme / figure[i])
        if nb_opt > nombre[i]:
            nb_opt = nombre[i]
        if(nb_opt != 0):
            somme = round(somme - figure[i] * nb_opt, 2)
            billets_rendus[figure[i]] = nb_opt
        i+=1
    return billets_rendus
             

print(rendu_monnaie(12.47, {2:6, 5:3, 20:1, 10:0, 0.50:5, 0.10:60, 0.02: 12, 0.01:56}))
