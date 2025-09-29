LST_MOT = ["jouer", "bonjour", "punir", "jour", "aurevoir", "revoir", "pouvoir", "cour", "abajour", "finir", "aimer"]
LST_MOT_BIS = ["jouer", "bonjour", "punir", "jour", "aurevoir", "revoir", "pouvoir", "cour", "abajour", "finir", "aimer", 'avoir']

def mots_Nlettres(lst_mot, n):
    """Renvoie la liste des mots de lst_mot ayant exactement  n lettres."""
    mots = []
    for mot in lst_mot:
        if len(mot) == n:
            mots += [mot]
    return mots



print("Mots de 5 lettres :", mots_Nlettres(LST_MOT, 5))  # ['jouer', 'punir', 'finir', 'aimer']
print("Mots de 4 lettres :", mots_Nlettres(LST_MOT, 4))  # ['jour', 'cour']
print("Mots de 7 lettres :", mots_Nlettres(LST_MOT, 7))  # ['bonjour', 'revoir']
print("Mots de 8 lettres :", mots_Nlettres(LST_MOT, 8))  # ['aurevoir', 'pouvoir', 'abajour']

#tester les limites
def commence_par(mot, prefixe):
    return mot[:len(prefixe)] == prefixe

print(commence_par('test', 'te'))

def termine_par(mot, suffixe):
    return mot[len(mot) - len(suffixe):] == suffixe

print(termine_par('teest', 'st'))

def finissent_par(lst_mot, suffixe):
    res =[]
    for mot in lst_mot:
        if termine_par(mot, suffixe):
            res += [mot]
    return res
    
def commencent_par(lst_mot, prefixe):
    res =[]
    for mot in lst_mot:
        if commence_par(mot, prefixe):
            res += [mot]
    return res

print(commencent_par(LST_MOT, 'jo'))
print(finissent_par(LST_MOT, 'our'))



def liste_mots(lst_mot: list, prefixe: str, suffixe: str, n: int):
    res = []
    tmp1 = mots_Nlettres(lst_mot, n)
    tmp2 = commencent_par(tmp1, prefixe)
    res = finissent_par(tmp2, suffixe)
    return res

print("liste de mot", liste_mots(LST_MOT_BIS, 'a', 'r', 5))

def dictionnaire(fichier: str):
    res = []
    f = open('./' + fichier, "r")
    mot = f.readline()
    while mot != "":
        res += [mot.rsplit('\n')[0]]
        mot = f.readline()
    return res

print(dictionnaire('words.txt'))