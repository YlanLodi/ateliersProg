TRANCHES = [11497, 29315, 83823, 180294]
TAUX = [11, 30, 41, 45]

#ajouter quotient famillail
def calculer_mes_imports(mon_revenu : int) -> int:
    revenu = mon_revenu
    impots = 0
    for i in range (len(TRANCHES) - 1, -1, -1):
        if revenu > TRANCHES[i]:
            impots = impots + (abs(revenu - TRANCHES[i]) * TAUX[i] / 100)
            revenu = TRANCHES[i]

    return impots

print(calculer_mes_imports(32000))