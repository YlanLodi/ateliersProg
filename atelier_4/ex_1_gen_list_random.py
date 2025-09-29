import random as rd

def gen_list_random_int(int_nbr:int = 10, int_binf:int = 0, int_bsup:int = 10)->list:
    res = []
    for i in range(int_nbr):
        res += [rd.randint(int_binf, int_bsup)]
    return res

print(gen_list_random_int(10, 0, 8))