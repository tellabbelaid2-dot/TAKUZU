import random
import sys


"""
Ce programme génère une solution Takuzu aléatoire pour une carte de taille n*n indiquée en ligne de commande.
Il est utilisé pour les tests, notamment dans le script «executer_tests.sh».
"""

def random_test(n:int):
    line=""
    for i in range(0,n):
        for x in range(0, n):
            line+=f"{random.randint(0,1)} "
        line+="\n"
    print(line)
    return line

if __name__ == "__main__":
    if len(sys.argv)!=2:
        print("Erreur, taille de la table manquante")
        sys.exit(1)
    else:
        random_test(int(sys.argv[1]))