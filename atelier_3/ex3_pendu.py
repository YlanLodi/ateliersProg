import random as rd

def places_lettre(ch : str, mot : str) -> list:
    if len(ch) != 1:
        raise ValueError("La valeur ne correspond pas à un char")
    
    emplacements = []

    for i in range(len(mot)):
        if mot[i] == ch:
            emplacements += [i]

    return emplacements

# print(places_lettre('b','bonjour'))
# print(places_lettre('a','bonjour'))
# print(places_lettre('m','maman'))

def outputStr(mot: str, lpos: list) -> str:
    if not lpos:
        return ('_ ' * len(mot)).strip()

    resultat = ''
    for i in range(len(mot)):
        if i in lpos:
            resultat += mot[i] + ' '
        else:
            resultat += '_ '

    return resultat.strip()


# print(outputStr('bonjour', []))
# print(outputStr('bonjour', [0]))
# print(outputStr('bonjour', [0,1,4]))
# print(outputStr('bon', [0,1,2]))
# print(outputStr('maman', [1,3]))

def runGame():
    dictCapitales = buildDict(buildList('capitales.txt'))
    diff = choixDifficulte()
    mot = choixAleaTailleMot(dictCapitales, diff)
    lst = []
    res = outputStr(mot, lst)
    nbCoupsPerdus = 0
    print(res)
    while '_' in res and nbCoupsPerdus < 5:
        tmp = res
        ch = input('Saisissez un charactère : ')
        lst += places_lettre(ch, mot)
        res = outputStr(mot, lst)
        print(res)
        if(tmp == res):
            nbCoupsPerdus += 1
    if('_' in res and nbCoupsPerdus == 5):
        print("perdu !, la capitale était : ", mot)
    else:
        print('Vous avez gagné !')
    return None


def buildList(fileName: str)-> list:
    res = []
    file = open(fileName, "r", encoding="utf-8")
    content = file.readlines()
    for mot in content:
        res += [mot.lower().strip()]
    file.close()

    return res


def buildDict(lst: list)-> dict:
    res = {}
    for capitale in lst:
        if len(capitale) in res:
            res[len(capitale)] += [capitale]
        else:
            res[len(capitale)] = [capitale]
    return res

def selectWord(sorted_word: dict, word_len:int)-> str:
    res = ""
    return sorted_word[word_len][rd.randint(0, len(sorted_word[word_len]))]

def choixDifficulte()->int:
    res = ""
    diff = int(input("Veuillez choisir la difficulté de la partie : (1: facile, 2: moyen, 3: difficile) : "))
    while diff not in [1, 2, 3]:
        diff = int(input("Veuillez choisir la difficulté de la partie : (1: facile, 2: moyen, 3: difficile) : "))
    return diff

def choixAleaTailleMot(sorted_word, difficulte: int)->str:
    """
    diffuculte : un nbr entre 1 et 3 inclu
    """
    match difficulte:
        case 1:
            return selectWord(sorted_word, rd.randint(min(sorted_word.keys()), 6))
        case 2:
            return selectWord(sorted_word, rd.randint(7, 8))
        case 3:
            return selectWord(sorted_word, rd.randint(9, max(sorted_word.keys())))
        case _:
            raise ValueError('Une erreur s\'est produite')

runGame()