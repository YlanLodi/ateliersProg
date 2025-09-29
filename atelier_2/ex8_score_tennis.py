SCORES_TRADUITS = (0, 15, 30, 40, 'av')
ACCEPTED_INPUT = ('1', '2')

def get_player_name(ind:int)->str:
    """
    Fonction qui demande à l'utilisateur de saisir le nom du joueur
    ind : int - le numéro du joueur
    return : str - le nom du joueur 
    """
    return input(f'Saisissez le nom du joueur {ind} : ').strip()


def get_vainqueur_round(joueur_1:str, joueur_2: str)-> str:
    """
    Foncion qui demande à l'utilisateur de saisir le vainqueur du round
    joueur_1 : str - le nom du joueur 1
    joueur 2 : str - le nom du joueur 2
    return : str - l'indice du vainqueur (1 ou  2)
    """
    vainqueur_jeu = input(f'saisissez le gagnant du round (1 pour {joueur_1}, 2 pour {joueur_2}) : ')
    while vainqueur_jeu not in ACCEPTED_INPUT:
        print('valeur erronée')
        vainqueurJeu = input(f'saisissez le gagnant du round (1 pour {joueur_1}, 2 pour {joueur_2}) : ')
    return vainqueur_jeu

def incrementer_score(gagnant:str, score:dict)-> dict:
    """
    Fonction qui incrémente le score du match selon le gagnant du round
    gagnant : str - 1 ou 2
    score : dict - Le dictionnaire des scores
    return : dict - Le nouveau dictionnaire des score 
    """
    ind_gagnant = int(gagnant)
    ind_perdant = (ind_gagnant + 1) % 2

    if score['jeu'][ind_perdant] == 4:
        score['jeu'][ind_perdant] = 3
    elif score['jeu'][ind_gagnant] == 4 or (score['jeu'][ind_gagnant] == 3 and score['jeu'][ind_perdant] < 3):
            score['jeu'][ind_gagnant] = 0
            score['jeu'][ind_perdant] = 0
            score = incrementer_score_set(ind_gagnant, score)

    else:
        score['jeu'][ind_gagnant] += 1


def incrementer_score_set(ind_gagnant:int, score:dict)->dict:
    ind_perdant = (ind_gagnant + 1) % 2
    score['set'][ind_gagnant] += 1
    if (score['set'][ind_gagnant] == 6 and score['set'][ind_gagnant] < 6) or score['set'][ind_gagnant] == 7:
        score['jeu'][ind_gagnant] = 0
        score['jeu'][ind_perdant] = 0
        score = incrementer_score_match(ind_gagnant, score)
    return score

def incrementer_score_match(ind_gagnant:int, score:dict)->dict:
    score['match'][ind_gagnant] += 1
    return score

# def getGagnat(score:dict):


def scoreTennis()->None:
    """
    Fonction qui détermine le gagnant d'un match de tennis
    """
    joueur_1 = get_player_name(1)
    joueur_2 = get_player_name(2)
    scoreRoundJ1 = 0
    scoreRoundJ2 = 0
    scoreSetJ1 = 0
    scoreSetJ2 = 0
    scoreMatchJ1 = 0
    scoreMatchJ2 = 0
    score = {'jeu' : [0, 0], 'set': [0, 0], 'match': [0, 0]}
    gagnant = ""
    afficherSetScore = False

    while gagnant == "":
        vainqueurJeu = get_vainqueur_round(joueur_1, joueur_2)
        
        # if vainqueurJeu == '1':
        #     if scoreRoundJ2 == 4:
        #         scoreRoundJ2 = 3
        #     elif scoreRoundJ1 == 4 or (scoreRoundJ1 == 3 and scoreRoundJ2 < 3):
        #             scoreRoundJ1 = 0
        #             scoreRoundJ2 = 0
        #             scoreSetJ1 += 1
        #             afficherSetScore = True

        #     else:
        #         scoreRoundJ1 += 1
        # else :
        #     if scoreRoundJ1 == 4:
        #         scoreRoundJ1 = 3
        #     elif scoreRoundJ2 == 4 or (scoreRoundJ2 == 3 and scoreRoundJ1 < 3):
        #             scoreRoundJ1 = 0
        #             scoreRoundJ2 = 0
        #             scoreSetJ2 += 1
        #             afficherSetScore = True

        #     else:
        #         scoreRoundJ2 += 1
        incrementer_score(vainqueurJeu, score)

        print('Affichage du score du round : ', joueur_1, ' : ', SCORES_TRADUITS[scoreRoundJ1], ', ', joueur_2, ' : ', SCORES_TRADUITS[scoreRoundJ2])

        if scoreSetJ1 == 6 and scoreSetJ2 < 6:
            scoreMatchJ1 += 1
            scoreSetJ1 = 0
            scoreSetJ2 = 0
        elif scoreSetJ2 == 6 and scoreSetJ1 < 6:
            scoreMatchJ2 += 1
            scoreSetJ1 = 0
            scoreSetJ2 = 0
        elif scoreSetJ1 == 7:
            scoreMatchJ1 += 1
            scoreSetJ1 = 0
            scoreSetJ2 = 0
        elif scoreSetJ2 == 7:
            scoreMatchJ2 += 1
            scoreSetJ1 = 0
            scoreSetJ2 = 0

        if afficherSetScore:
            print('Affichage du score du set : ', joueur_1, ' : ', scoreSetJ1, ' set, ', joueur_2, ' : ', scoreSetJ2, 'set')


        if scoreMatchJ1 == 3:
            gagnant = joueur_1
        elif scoreMatchJ2 == 3:
            gagnant = joueur_2

        if afficherSetScore and (scoreMatchJ1 > 0 or scoreMatchJ2 > 0):
                print('Affichage du score du match : ', joueur_1, ' : ', scoreMatchJ1, ' match, ', joueur_2, ' : ', scoreMatchJ2, 'match')

        afficherSetScore = False

        
    print('et le gagnant est : ', gagnant)

scoreTennis()