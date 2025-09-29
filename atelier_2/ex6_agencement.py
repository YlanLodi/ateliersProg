def vitrine(nbEmplacement:int, lObjets:list)-> tuple:
    """
    fonction qui répartis les objets contenus dans lObjets dans DEUX etageres de nbEmplacements
    nbEmplacement : int - le nombre d'emplacements des étagères
    lObjets : la liste des objets à répartir dans les étagères
    retuen : la répartition des objets dans les étagères
    """
    etagere1 = []
    etagere2 = []

    while lObjets != []:
        e = lObjets[0]
        lObjets.remove(e)
        i = 1

        while e in lObjets:
            lObjets.remove(e)
            i += 1

        if i == 1 :
            if len(etagere1) < nbEmplacement and len(etagere1) <= len(etagere2) and e not in etagere1:
                etagere1.append(e)
            elif len(etagere2) < nbEmplacement and e not in etagere2:
                etagere2.append(e)
            else:
                raise ValueError("Impossible de répartir de façon unique les éléments")

        elif i == 2 and len(etagere1) < nbEmplacement and len(etagere2) < nbEmplacement:
            etagere1.append(e)
            etagere2.append(e)

        else:
            raise ValueError("Impossible de répartir de façon unique les éléments")
        
    return tuple([etagere1] + [etagere2])

nbEmplacement = 4
lObjets = [1,2,2,3,4,5,5]

print(vitrine(nbEmplacement, lObjets))
        