import random as rd

def extract_elements_list(list_in_which_to_choose, nbr_of_element_to_extract):
    lst = list_in_which_to_choose.copy()
    res = []
    if(nbr_of_element_to_extract > len(list_in_which_to_choose)):
        raise ValueError("Impossible de piocher plus d'élément que la liste n'en contient")
    for i in range(0, nbr_of_element_to_extract):
        ind = rd.randint(0, len(lst) - 1)
        res += [lst[ind]]
        del lst[ind]
    return res

if __name__ == 'main':
    lst_sorted=[i for i in range(10)]
    print('Liste de départ',lst_sorted)
    sublist = extract_elements_list(lst_sorted,5)
    print('La sous liste extraite est',sublist)
    print('Liste de départ après appel de la fonction est',lst_sorted)