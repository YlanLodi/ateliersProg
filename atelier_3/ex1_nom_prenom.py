def full_name(str_arg: str) -> str:
    nom, prenom = str_arg.strip().split(' ', 1)
    nom = nom.upper()
    prenom = prenom.capitalize()
    return f"{nom} {prenom}"

str_variable2test = 'bisgambiglia paul'
print(full_name(str_variable2test))

# 2) mail
def is_mail(str_arg: str) ->tuple:
    if '@' not in str_arg:
        return (0, 2)
    try:
        corp, domaine_full = str_arg.split('@', 1)
    except ValueError:
        return (0, 2)
    if not corp.isalnum():
        return (0, 1)
    if '.' not in domaine_full:
        return (0, 4)
    domaine, extension = domaine_full.split('.', 1)
    if not domaine or not extension:
        return (0, 3)
    return (1, 0)


str_variable2test = 'bisgambiglia_paul@univ-corse.fr'
print(is_mail(str_variable2test))
str_variable2test = 'bisgambiglia_paulOuniv-corse.fr'
print(is_mail(str_variable2test))
str_variable2test = 'bisgambiglia_paul@univ-corsePOINTfr'
print(is_mail(str_variable2test))
str_variable2test = '@univ-corse.fr'
print(is_mail(str_variable2test) )