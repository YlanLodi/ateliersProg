import random as rd

def mix_list(list_to_mix:list)->list:
    lst = list_to_mix.copy()
    res = []
    while lst:
        ind = rd.randint(0, len(lst) - 1)
        res += [lst[ind]]
        del lst[ind]
    return res

# Test de votre code
if __name__ == 'main':
    lst_sorted=[i for i in range(10)]
    print(lst_sorted)
    print('Liste triée de départ',lst_sorted)
    mixed_list=mix_list(lst_sorted)
    print('Liste mélangée obtenue',mixed_list)
    print('Liste triée de départ après appel à mixList, elle doit êtreinchangée',lst_sorted)
    #assert (cf. doc en ligne) permet de vérifier qu’une condition
    #est vérifiée en mode debug (désactivable)
    assert lst_sorted != mixed_list,"Les deux listes doivent être différenteaprès l'appel à mixList..."