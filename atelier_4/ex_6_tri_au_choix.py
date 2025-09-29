import random as rd
import time as time

def sort_list(lst: list) -> list:
    tmp = lst.copy()
    res = []
    
    left, right = 0, len(tmp) - 1
    while tmp:
        if len(tmp) == 1:
            res.insert(left, tmp[0])
            del tmp[0]
        else:
            indMin = 0
            indMax = 0
            for i in range(1, len(tmp)):
                if tmp[i] > tmp[indMax]:
                    indMax = i
                if tmp[i] < tmp[indMin]:
                    indMin = i
            res.insert(left, tmp[indMin])
            res.insert(right, tmp[indMax])
            left += 1
            right -= 1
            if indMax > indMin:
                del tmp[indMax]
                del tmp[indMin]
            else:
                del tmp[indMin]
                del tmp[indMax]
    
    return res



conf1 = [i for i in range(10000)]
conf2 = [i for i in range(10000, 0, -1)]
conf3 = [rd.randint(0, 10000) for i in range(10000)]

start_1_sorted = time.perf_counter()
sorted(conf1)
end_1_sorted = time.perf_counter()

start_1_pers = time.perf_counter()
sort_list(conf1)
end_1_pers= time.perf_counter()


start_2_sorted = time.perf_counter()
sorted(conf2)
end_2_sorted = time.perf_counter()

start_2_pers = time.perf_counter()
sort_list(conf2)
end_2_pers= time.perf_counter()


start_3_sorted = time.perf_counter()
sorted(conf3)
end_3_sorted = time.perf_counter()

start_3_pers = time.perf_counter()
sort_list(conf3)
end_3_pers= time.perf_counter()

diff_1_sorted = end_1_sorted - start_1_sorted
diff_1_pers = end_1_pers - start_1_pers
diff_2_sorted = end_2_sorted - start_2_sorted
diff_2_pers = end_2_pers - start_2_pers
diff_3_sorted = end_3_sorted - start_3_sorted
diff_3_pers = end_3_pers - start_3_pers

print(f'Pour la fonction sorted, liste 1 le temps d\éxécution est : {diff_1_sorted}')
print(f'Pour la fonction pers, liste 1 le temps d\éxécution est : {diff_1_pers}')
print(f'Pour la fonction sorted, liste 2 le temps d\éxécution est : {diff_2_sorted}')
print(f'Pour la fonction pers, liste 2 le temps d\éxécution est : {diff_2_pers}')
print(f'Pour la fonction sorted, liste 3 le temps d\éxécution est : {diff_3_sorted}')
print(f'Pour la fonction pers, liste 3 le temps d\éxécution est : {diff_3_pers}')


# Trace
# Pour la fonction sorted, liste 1 le temps d\éxécution est : 0.0001724999165162444
# Pour la fonction pers, liste 1 le temps d\éxécution est : 2.603295600041747
# Pour la fonction sorted, liste 2 le temps d\éxécution est : 0.0001382000045850873
# Pour la fonction pers, liste 2 le temps d\éxécution est : 2.47805120004341
# Pour la fonction sorted, liste 3 le temps d\éxécution est : 0.0019259999971836805
# Pour la fonction pers, liste 3 le temps d\éxécution est : 2.2552269001025707