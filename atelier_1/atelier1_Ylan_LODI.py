#ex 1
def message_imc(imc: float) -> str:
    imc_step = [16.5, 18.5, 25, 30, 35, 40]
    imc_msg = ['dénutrtition ou famine', 'maigreur', 'corpulence normale',
               'surpoids', 'obésité modérée', 'obésité sévère']
    msg = ""
    i = 0

    if (imc > imc_step[-1]):
        msg = "Obésité morbide"

    else :
        while (imc >= imc_step[i] and i < (len(imc_step) - 1)):
            i += 1
        if i < len(imc_msg):
            msg = imc_msg[i]

    return (msg)

print(message_imc(43))

# ex 2
def est_bissextile(annee: int)-> bool:
    return ((annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0)

print(est_bissextile(2016))
print(est_bissextile(2000))
print(est_bissextile(1900))
print(est_bissextile(233))
        
# Ex 3
import math as m
def get_distance(xa: float, ya: float, za: float, xb: float, yb: float, zb: float)-> float:
    return m.sqrt((xb - xa)**2 + (yb - ya)**2 + (zb - za)**2)

# Ex 4
def verif_ineg_trian(a:float, b:float, c:float)-> bool:
    return (
            a < b + c and
            b < a + c and
            c < a + b
        )   

UNITE_ORDRE = ['t', 'q', '', 'kg', 'hg', 'dg', 'g', 'dg', 'ct', 'mg']

# Ex 5
def conversion(poids:int, unite_1:str, unite_2:str):
    res = 0

    if (unite_1 not in UNITE_ORDRE or unite_2 not in UNITE_ORDRE or unite_1 != '' or unite_2 != ''):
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

#Ex 6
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

TRANCHES = [11497, 29315, 83823, 180294]
TAUX = [11, 30, 41, 45]

#Ex 7
def calculer_mes_imports(mon_revenu : int) -> int:
    revenu = mon_revenu
    impots = 0
    for i in range (len(TRANCHES) - 1, -1, -1):
        if revenu > TRANCHES[i]:
            impots = impots + (abs(revenu - TRANCHES[i]) * TAUX[i] / 100)
            revenu = TRANCHES[i]

    return impots

print(calculer_mes_imports(32000))