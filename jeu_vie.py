import random


def create_grid(largeur, hauteur):
    Grid = []
    for i in range (hauteur) :
        liste = []
        for j in range (largeur) :
            liste.append(False)
        Grid.append(liste)
    return Grid



def initialiser(grille, taux_remplissage):
    for i in range(len(grille)):
        for j in range (len(grille[i])) :
            tirage = random.randint (0 , 99)
            if tirage < taux_remplissage :
                grille[i][j] = True
            else :
                grille[i][j] = False



def obtenir_largeur(grille):     #LE NOMBRE DE COLONNES DAND LA GRILLE
    larg = 0
    for i in range (len(grille[0])) :
        larg = larg + 1
    return larg



def obtenir_hauteur(grille):
    haut = 0
    for i in range(len(grille)) :
        haut = haut + 1
    return haut







def est_vivante(grille, x, y):
     haut = obtenir_hauteur(grille)
     larg = obtenir_largeur(grille)
     if  y >= 0   and   x >= 0   and   y < haut    and   x < larg :
         if grille[y][x] == True :
             return True
         else :
             return False
     else :
         return False






def nombre_voisins_vivants(grille, x, y):
    compteur = 0
    haut = obtenir_hauteur(grille)
    larg = obtenir_largeur(grille)

    min_y = max (0,y-1)
    max_y = min (haut-1,y+1)
    min_x = max (0,x-1)
    max_x = min (larg-1,x+1)

    for i in range (min_y , max_y+1) :
        for j in range (min_x , max_x+1) :
            if i == y and j == x:
                continue
            if grille[i][j] == True :
                compteur = compteur + 1
    return compteur







def va_naitre_ou_continuer_a_vivre(grille, x, y):
    etat = est_vivante(grille, x, y)
    nb_vivantes = nombre_voisins_vivants(grille, x, y)

    if  etat == True :
        if nb_vivantes == 2  or  nb_vivantes == 3 :
            return True
        elif  nb_vivantes < 2   or  nb_vivantes > 3 :
            return False
    elif etat == False   and   nb_vivantes == 3 :
        return True
    else :
        return False





def calculer_nouvelle_generation(grille) :
    haut = obtenir_hauteur(grille)
    larg = obtenir_largeur(grille)
    grid_tmp = create_grid(larg , haut)

    for y in range (haut) :
        for x in range (larg) :
             etat = va_naitre_ou_continuer_a_vivre(grille, x, y)
             if etat == True :
                 grid_tmp[y][x] = True
             else :
                 grid_tmp[y][x] = False

    for i in range (haut) :
        for j in range (larg) :
            grille[i][j] = grid_tmp[i][j]




def afficher(grille): 
    larg = obtenir_largeur(grille)
    haut = obtenir_hauteur(grille)
   
    for i in range (haut) :
        for j in range (larg) :
            if grille[i][j] == True :
                print("#" , end="")
            else :
                print("." , end="")
        print()




def simuler_jeu_de_la_vie(largeur, hauteur, taux_remplissage, nb_generations):

    grille = create_grid(largeur, hauteur)
    
    initialiser(grille, taux_remplissage)
    print("LA GRILLE APRES LE REMPLISSAGE :" )
    afficher(grille)


    x = int(input("ENTREZ LE NUMERO DE COLONNE :"))
    y = int(input("ENTREZ LE NUMERO DE LIGNE :"))
    print("CETTE CELLULE EST VIVANTE :", est_vivante(grille, x, y))


    print("LE NOMBRE DE VOISINS VIVANTS EST :")
    print(nombre_voisins_vivants(grille, x, y))

    for generation in range(nb_generations):
        calculer_nouvelle_generation(grille)
        print("\nGENERATION", generation + 1, ":")
        afficher(grille)
    




simuler_jeu_de_la_vie(3, 3, 0, 2)





