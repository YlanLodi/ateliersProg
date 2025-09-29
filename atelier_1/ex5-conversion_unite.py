unite_ordre = ['t', 'q', '', 'kg', 'hg', 'dg', 'g', 'dg', 'ct', 'mg']

def conversion(poids:int, unite_1:str, unite_2:str):
    res = 0

    if (unite_1 not in unite_ordre or unite_2 not in unite_ordre or unite_1 != '' or unite_2 != ''):
        raise ValueError ("une des unités est erronée")
    
    if(unite_1 == unite_2):
        res = poids

    else:
        index_unite_1 = unite_ordre.index(unite_1)
        index_unite_2 = unite_ordre.index(unite_2)
        step = abs(index_unite_1 - index_unite_2)
        if (index_unite_1 > index_unite_2):
            res = poids / (10 ** step)
        elif (index_unite_1 < index_unite_2):
            res = poids * (10 ** step)
    return res

# print(conversion(45, 'kg', 'g'))
# print(conversion(1, 't', 'kg'))

# print(conversion(45, 'g', 'kg'))
# print(conversion(1, 'kg', 't'))

#revoir tests
def conversionBis(poids:int, unite_1:str, unite_2:str):
    unite={'hg' : 100, 'dag' : 10, 'kg' : 1000, 't' : 100000, 'q' : 10000, 'g': 1, 'dc': 0.1, 'cg': 0.01, 'mg': 0.001}
    res = 0
    
    if (unite_1 not in unite or unite_2 not in unite):
        raise ValueError ("une des unités est erronée")
    
    res = poids * (unite[unite_1] / unite[unite_2])

    return res

print(conversionBis(2, 'kg', 'g'))
print(conversionBis(2, 'mg', 'q'))

print(conversionBis(2, 'kg', 'cg'))
print(conversionBis(2, 'cg', 'kg'))