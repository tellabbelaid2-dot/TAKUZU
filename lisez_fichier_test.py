import sys
import re
def liser_fichier_test(fichier_string:str):
    """
    Fichier contient des valeurs 0, 1 chaque ligne, séparer avec des espaces entre elles et 
    des lignes par des nouvelles espaces, comme suit (example pour 4x4):

    1 0 1 0
    0 1 0 1
    1 0 1 0
    0 1 0 1
    """
    if fichier_string:
        try:
            f= open(fichier_string, "r")
        except FileNotFoundError:
            print(f"Erreur, fichier inexistante: {fichier_string}")
            sys.exit(1)
        #taille_tab_l=fichier_string.split("/")[-1].split("_")[-1].split(".")[0].split("x") #extraire la taille de tableau de la nom du fichier du test
        #print(taille_tab_l)
        #taille_tab=int(taille_tab_l[0])*int(taille_tab_l[1])
    #print(num_vars)
    res = []
    i=1
    solution_to_check = {}
    taille_tab=0
    if fichier_string:
        res=f.readline().strip().split()
    else:
        res=input().strip().split()
    taille_tab=len(res)**2
    #print(taille_tab)
    for elem in res:
            solution_to_check[i]=int(elem)
            i+=1
    while i<=taille_tab:
        if fichier_string:
            res=f.readline().strip().split()
        else:
            res=input().strip().split()
        if not res:
            break
        if i > taille_tab:
            print("Erreur, taille de tableau incorrecte pour test")
        for elem in res:
            solution_to_check[i]=int(elem)
            i+=1


    #print(solution_to_check)
    if fichier_string:
        f.close()
    return solution_to_check, taille_tab