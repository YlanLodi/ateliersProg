import random


def chooseMove(player_name:str):
    """ 
        Fonction qui retourne le choix du joueur
        player_name : string - Le nom du joueur qui doit choisir
        return : le choix du joueur
    """
    choice = input("{nom} faîtes votre choix parmi (pierre, papier, ciseaux): ".format(nom = player_name))
    while choice not in choice_list:
            print("Je n'ai pas compris votre réponse, ")
            choice = input("{nom} faîtes votre choix parmi (pierre, papier, ciseaux): ".format(nom = player_name))
    return choice

choice_list = ['pierre', 'ciseaux', 'papier']

def player1Win(move_p1:str, move_p2:str):
    """
        Fonction qui détermine si le joueur 1 à remporté la manche
        move_p1 : string - Le choix du joueur 1
        move_p2 : string - Le choix du joueur 2
        return : bool - si le joueur 1 à gagné ou non
    """
    return (choice_list.index(move_p1) == (choice_list.index(move_p2) - 1) % 3)


def play():
    """
        Fonction qui gère le jeu
    """
    score_p1 = 0 # variable qui suit le score du joueur 1
    nb_round = 0 # variable qui compte le nombre de round
    continuer = True # variable qui arrete le jeux, ou le fait continuer
    score_p2 = 0 # variable qui suit le score du joueur 2
    
    #variable qui détermine si le joueur 1 veut jouer contre un ordinateur ou non 
    play_with_robot = input("Voulez-vous jouer contre l'ordinateur (Max 5 parties) O/N ? " )

    #détermine si le joueur 1 veut jouer avec un robot ou non, si l'utilisateur rentre une valeur erronée
    while play_with_robot not in ['O', 'N']:
        print("Je n'ai pas compris votre réponse")
        play_with_robot = input("Voulez-vous jouer contre l'ordinateur (Max 5 parties) O/N ? " )

    #assignation du joueur 1    
    player_one = input("Quel est votre nom ? ")
    print("Bienvenu ",player_one, " nous allons jouer ensemble \n")

    #assignation du joueur 2
    if play_with_robot == 'O':
        player_two = 'Machine'
    else:
        player_two = input("Quel est le nom du deuxième joueur ? ")
        print("Bienvenu ", player_two, " nous allons jouer ensemble \n")

    #mise en place du round
    while continuer:
        nb_round += 1 
        # joueur 1 décide de son coup
        choice_p1 = chooseMove(player_one) 

        #Le robot joue aléatoirement si on joue contre un robot
        if play_with_robot == 'O': 
            choice_p2 = choice_list[random.randint(0, 2)]

        #Dans le cas contraire, le second joueur décide son coup
        else:
            choice_p2 = chooseMove(player_two)


        #On affiche les choix de chacun
        print("\nSi on récapitule :",player_one, choice_p1, "et", player_two, choice_p2)

        #On regarde qui a gagné cette manche, on calcule les points et on affiche le résultat
        # On regarde le null
        if choice_p1 == choice_p2 :
            winner = "aucun de vous, vous être ex æquo"
            print("Les scores à l'issue de cette manche sont donc",player_one, score_p1, "et", player_two, score_p2, "\n")

        # Si non null, on détermine le gagnant et incrémente son score
        elif player1Win(choice_p1, choice_p2):
            winner = player_one
            score_p1 = score_p1 + 1

        else:
            winner = player_two
            score_p2 = score_p2 + 1

        print("le gagnant est", winner)
        print("Les scores à l'issue de cette manche sont donc", player_one, score_p1, "et", player_two, score_p2, "\n")

        # le nombre maximal de round est 5, au bout du 5e round, le jeux s'arrête, les joueurs  peuvent aussi décider de l'arrêt du match
        if nb_round == 5:
            continuer = False
        else:
            more_round = input("Souhaitez vous refaire une partie {} contre {} ? (O/N) ".format(player_one, player_two))
            while more_round not in ['O', 'N']:
                more_round = input("Souhaitez vous refaire une partie {} contre {} ? (O/N) ".format(player_one, player_two))
            if more_round == 'N':
                continuer = False  
            
    if not continuer:
        print("Merci d'avoir joué ! A bientôt")

#Test Player1Win
# print(player1Win('papier', 'ciseaux'), '\n') #F
# print(player1Win('ciseaux', 'papier'), '\n') #T

# print(player1Win('pierre', 'ciseaux'), '\n') #T
# print(player1Win('ciseaux', 'pierre'), '\n') #F

# print(player1Win('pierre', 'papier'), '\n') # F
# print(player1Win('papier', 'pierre'), '\n') # T

play()