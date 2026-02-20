from generer_regle import *
import sys

def creer_dimacs(n:int):
    """
    cette fonction crée les fichiers DIMACS pour une carte takuzu de taille n*n
    """
    if n%2==1 or n<4:
           print(f"Erreur, valeur pour regle incorrecte: {n}")
           sys.exit(1)
    #num_vars=n*n
    dimacs_str = generate_dimacs_regle_1(n)
    output_filename = "regle1.dimacs"
    with open(output_filename, "w") as f:
            f.write(dimacs_str)

    print(f"Fichier DIMACS généré et écrit sur {output_filename}.")

    dimacs_str = generate_dimacs_regle_2(n)
    output_filename = "regle2.dimacs"
    with open(output_filename, "w") as f:
            f.write(dimacs_str)

    print(f"Fichier DIMACS généré et écrit sur {output_filename}.")


    dimacs_str = generate_dimacs_regle_3(n)
    output_filename = "regle3.dimacs"
    with open(output_filename, "w") as f:
            f.write(dimacs_str)

    print(f"Fichier DIMACS généré et écrit sur {output_filename}.")

