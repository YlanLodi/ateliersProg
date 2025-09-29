def est_bissextile(annee: int)-> bool:
    return ((annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0)

print(est_bissextile(2016))
print(est_bissextile(2000))
print(est_bissextile(1900))
print(est_bissextile(233))
        