import random as rd
import time as time
from ex2_mix_list import mix_list as mix
from ex4_random_picks_list import extract_elements_list as extract

def testMixShuffle():
    lst = [i for i in range(0,99999)]

    start_rd = time.perf_counter()
    rd.shuffle(lst)
    end_rd = time.perf_counter()

    start_mix = time.perf_counter()
    mix(lst)
    end_mix = time.perf_counter()

    diff_rd = end_rd - start_rd
    diff_mix = end_mix - start_mix

    print(f'Pour la fonction mix_list, le temps d\éxécution est : {diff_mix}')
    print(f'Pour shuffle de rd, le temps d\éxécution est : {diff_rd}')

def testExtractSample():
    lst = [i for i in range(0,99999)]
    nb_elements = 120

    start_rd = time.perf_counter()
    rd.sample(lst, nb_elements)
    end_rd = time.perf_counter()

    start_extract = time.perf_counter()
    extract(lst, nb_elements)
    end_extract = time.perf_counter()

    diff_rd = end_rd - start_rd
    diff_extract = end_extract - start_extract

    print(f'Pour la fonction extract_elements_list, le temps d\éxécution est : {diff_extract}')
    print(f'Pour sample de rd, le temps d\éxécution est : {diff_rd}')

def testOperateurInVsWhile():
    lst = [i for i in range (0, 130000)]
    #long parcours
    start_in_lg = time.perf_counter()
    120000 in lst
    end_in_lg = time.perf_counter()

    start_while_lg = time.perf_counter()
    i = 0
    while lst[i] != 120000:
        i+=1
    end_while_lg = time.perf_counter()

    #court parcours
    start_in_court = time.perf_counter()
    789 in lst
    end_in_court = time.perf_counter()

    start_while_court = time.perf_counter()
    i = 0
    while lst[i] != 789:
        i+=1
    end_while_court = time.perf_counter()

    start_for_parcours = time.perf_counter()
    for i in range(0, len(lst)):
        if(lst[i]==12000):
            None
    end_for_parcours = time.perf_counter()

    diff_in_lg = end_in_lg - start_in_lg
    diff_while_lg = end_while_lg - start_while_lg
    diff_in_court = end_in_court - start_in_court
    diff_while_court = end_while_court - start_while_court
    diff_for_parcours = end_for_parcours - start_for_parcours

    print(f'Pour l\opérateur in, avec un parcours long le temps d\'exec est de : {diff_in_lg}')
    print(f'Pour while, avec un parcours long le temps d\'exec est de {diff_while_lg}')
    print(f'Pour l\opérateur in, avec un parcours court le temps d\'exec est de : {diff_in_court}')
    print(f'Pour while, avec un parcours court le temps d\'exec est de: {diff_while_court}')
    print(f'Pour for, avec un parcours total court le temps d\'exec est de: {diff_for_parcours}')


# testMixShuffle()
# testExtractSample()
testOperateurInVsWhile()

''' Traces
Pour la fonction mix_list, le temps d\éxécution est : 0.8849672999931499
Pour shuffle de rd, le temps d\éxécution est : 0.051278900005854666
Pour la fonction extract_elements_list, le temps d\éxécution est : 0.004147400031797588
Pour sample de rd, le temps d\éxécution est : 0.0002193999825976789
'''