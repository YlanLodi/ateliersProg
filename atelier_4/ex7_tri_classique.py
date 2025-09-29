import random as rd
import time as time
from ex_6_tri_au_choix import sort_list 

LST = [rd.randint(0, 10000) for i in range(1000)]

start_pers = time.perf_counter()
sort_list(LST)
end_pers = time.perf_counter()

diff_pers = end_pers - start_pers
print(f'Pour le tri insertion, le temps d\éxécution est : {diff_pers}')


def stupid_sort(lst_to_sort: list)-> list:
   
    isSorted = False
    lst = lst_to_sort.copy()
    while isSorted == False:
        i, j = 0, 1
        while j < len(lst) and lst[i] <= lst[j]:
            i += 1
            j += 1
        if j == len(lst):
            isSorted = True
        else:
            rd.shuffle(lst)
    return lst


# print(stupid_sort([4, 2, 3, 1, 7, 4, 5, 1, 56, 5]))

def tri_insertion(list_to_sort: list)-> list:
    lst = list_to_sort.copy()
    for i in range(0, len(lst)):
        x = lst[i]
        j = i - 1
        while j >= 0 and lst[j] > x:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = x
    return lst

# my_lst_to_sort = [170, 45, 75, 90, 2, 24, 802, 66]
# print(tri_insertion(my_lst_to_sort))

start_insertion = time.perf_counter()
tri_insertion(LST)
end_insertion = time.perf_counter()

diff_insertion = end_insertion - start_insertion
print(f'Pour le tri insertion, le temps d\éxécution est : {diff_insertion}')

def tri_selection(list_to_sort: list)-> list:
    lst = list_to_sort.copy()
    n = len(list_to_sort)
    for i in range(n - 1): #le derneir element qui ne sera pas pris en compte, sera au final le plus grand des minimums donc le max et il va à la fin
        min = i
        for j in range(i + 1, n):
            if lst[j] < lst[min]:
                min = j
        if min != i:
            tmp = lst[i]  
            lst[i] = lst[min]
            lst[min] = tmp    
    return lst

# my_lst_to_sort = [170, 45, 75, 90, 2, 24, 802, 66]
# print(tri_selection(my_lst_to_sort))

start_selection = time.perf_counter()
tri_selection(LST)
end_selection = time.perf_counter()

diff_selection = end_selection - start_selection
print(f'\nPour le tri selection, le temps d\éxécution est : {diff_selection}')




