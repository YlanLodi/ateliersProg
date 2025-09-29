# Liste des types de lettre valable
mail_type_list = ['verte', 'prioritaire', 'ecopli', 'colissimo outre-mer', 'cecogramme']
# Liste des poids des lettres avec leur prix
mail_price = {'verte': {'poids' : [20, 100, 250, 500, 1000, 3000],
                        'price' : [1.16, 2.32, 4, 6, 7.5, 10.5],
                        'tax': {'OM1' : 0.05, 'OM2' : 0.11}},
              'prioritaire' : {'poids' : [20, 100, 250, 500, 3000], 
                               'price' : [1.43, 2.86, 5.26, 7.89, 11.44],
                               'tax': {'OM1' : 0.05, 'OM2' : 0.11}},
              'ecopli' : {'poids' : [20, 100, 250], 
                          'price': [1.14, 2.28, 3.92],
                          'tax': {'OM1' : 0.05, 'OM2' : 0.11}},
              'colissimo outre-mer' : {'poids' : [500, 1000, 2000, 5000, 10000, 15000, 30000], 
                          'price': [8.35, 11.2, 14.1, 23.65, 37.5, 75.85, 87.40],
                          'tax': {'OM1' : 0, 'OM2' : 0}},
              'cecogramme': {'poids' : [7000], 'price': [0], 'tax': {'OM1' : 0, 'OM2' : 0}}}
destination_list = {'France' : ['Métropole', 'Monaco', 'Andore'], 
                    'OM1' : ['Guyane', 'Guadeloupe', 'Martinique'],
                    'OM2' : ['Nouvelle-Caledonie', 'Polynesie française']}

 
def get_price(weight:int, type:str, destination:str):
    """
        Fonction qui retourne le prix de la lettre en fonction de ses caractéristiques
        weight : int - Le poids de la lettre en grammes
        type : str - le type de la lettre
        destination : str - la destination de la lettre
        return : float - le prix de la la lettre
    """
    price = 0

    mail_type_weight = mail_price[type]['poids'] # La liste des tranches de poids de la lettre
    i = 0 # indice

    while weight > mail_type_weight[i] and i < (len(mail_type_weight) - 1):
        i = i + 1

    if i == len(mail_type_weight):
        raise ValueError("Votre Colis est trop volumineux")
    
    price = mail_price[type]['price'][i]

    #calcul le surcout 
    if (destination == 'OM1' or destination == 'OM2') and 'tax' in mail_price[type] and i > 0:
        price = price + abs(mail_type_weight[i-1] - weight) * mail_price[type]['tax'][destination]

    return round(price, 2)

def print_type_choice(destination:str):
    """
        Fonction qui demande à l'utilisateur le type de lettre à poster
        destination : str - la destination de la lettre
        return : str - le type de la lettre
    """
    mail_type_list_final = list(mail_type_list)

    if(destination == 'France'):
        mail_type_list_final.pop(mail_type_list.index('colissimo outre-mer'))
    
    print('Les types de lettres sont:')
    for i in mail_type_list:
        print(' ', i)

    return None

def print_mail_destinations():
    """
        Fonction qui demande à l'utilisateur vers quelle destination il souhaite envoyer sa lettre
        return : str - la destination
    """
    print("Retrouvez ci-dessous la liste des destinations : ")
    for destination in destination_list:
        print("\t", destination, ": \n\t\t(",end="")
        for zone in destination_list[destination]:
            print(zone, end=", ")
        print(")\n")   
    
    return None

def display_cost():
    """
        Méthode qui permet de déterminer le prix d'une lettre et de l'afficher
    """
    price = get_price(weight, mail_type, destination)

    return None


# --- Destination
print_mail_destinations()
destination = input("choisir une destination : ")

while destination not in destination_list:
    print("choix invalide")
    print_mail_destinations()
    user_destination = input("choisir une destination : ")

# -- - Type
print_type_choice(destination)
mail_type = input('\nChoisissez votre type de lettre parmis les choix de la liste précédente : ' )
while mail_type not in mail_type_list:
    print('\nValeur erronée\n')
    print_type_choice(destination)
    mail_type = print_type_choice()

# --- Weight
weight = float(input('Rentrez le poids de votre colis (en grammes) au gramme près : '))
while weight <= 0:
    print('\nValeur erronée\n')
    weight = int(input('Rentrez le poids de votre colis (en grammes) au gramme près : '))

# --- cost
cost = get_price(weight, mail_type, destination)
print(f"pour une lettre de type {mail_type} et de {weight} grammes, le cout d'envoi est {cost} €")
