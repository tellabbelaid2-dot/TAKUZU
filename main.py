import z3 #sat solver choisi
import sys
from generer_regle import *
from creer_dimacs import *
from lisez_fichier_test import *





"""
Fonctions auxiliaires pour la programme principale
"""




def parse_dimacs(dimacs_file:str):
    """Convertir un fichier DIMACS cnf a une liste des clauses et des nombres totales des variables"""
    dimacs_string=""
    with open(dimacs_file, "r") as f:
        dimacs_string=f.read()
    clauses = []
    lignes=dimacs_string.strip().split('\n')
    num_vars=0
    max_var_trouve=0
    for ligne in lignes:
        ligne=ligne.strip()
        if not ligne or ligne.startswith('c'): 
              continue
        if ligne.startswith('p cnf'):
            parts=ligne.split()
            if len(parts) == 4:
                try: num_vars = int(parts[2])
                except ValueError: 
                    print(f"ERREUR, la ligne p cnf manquante: {ligne} dans fichier {dimacs_file}") 
                    return None, None
            continue
        try:
            literals = [int(x) for x in ligne.split() if x != '0']
            if literals:
                clauses.append(literals)
                max_actuel = max(abs(l) for l in literals)
                max_var_trouve = max(max_var_trouve, max_actuel)
        except ValueError:
            print(f"Erreur, ligne incorrecte: {ligne}")
            return None, None

    if num_vars == 0 and max_var_trouve > 0:
        num_vars = max_var_trouve
        print(f"Avertissement : ligne 'p cnf' absente ou déclarée avec 0 variables. Utilisation de la variable maximale trouvée : {num_vars}")
    elif num_vars > 0 and max_var_trouve > num_vars:
        print(f"Avertissement : l'index maximal de variable trouvé ({max_var_trouve}) est supérieur aux variables déclarées ({num_vars}). Utilisation de la valeur déclarée.")
    elif num_vars == 0 and max_var_trouve == 0:
        print("Erreur : aucune variable déclarée ou trouvée.")
        return None, None



    return clauses, num_vars











def ajouter_dimacs(fichier_nom:str, solution_a_verif:dict, z3_inst:z3.Solver):
    """
    ajouter les clauses trouver dans le fichier dimacs au sat solveur
    """


    clauses, num_vars = parse_dimacs(fichier_nom)

    #vérification de num_vars
    if num_vars < 0: 
        raise ValueError(f"Nombre de variables invalides (négative): {num_vars}")
    elif num_vars == 0 and clauses:
        print("Erreur, pendant la lecture, aucune variable déclaré/trouvé")
        max_sol_var = len(solution_a_verif.keys()) if solution_a_verif else 0
        if max_sol_var > 0:
            print(f"Essayant d'utiliser le nombre variable dans solution fournie par l'utilisateur: {max_sol_var}") 
            num_vars = max_sol_var
        else:
            raise ValueError("Impossible de déterminer le nombre de variables")
    elif num_vars == 0 and not clauses:
        print("DIMACS vide, (aucune variables, aucune clauses)")
    #elif num_vars > 0:
        #print(f"Trouver {len(clauses)} clauses, besoin d'encore {num_vars} variables")

    if solution_a_verif:
        #vérifier si solution est complete
        est_complete = True
        if num_vars > 0:
            cases_expecte = set(range(1, num_vars + 1)) #liste de valeurs de vecteurs expecté
            cases_donnees = set(solution_a_verif.keys()) #liste de valeurs dans la solution forunie
            if cases_expecte != cases_donnees:
                print("\nErreur : la solution fournie est incomplète ou comporte des numéros de variables incorrects.")
                manque = cases_expecte - cases_donnees
                extra = cases_donnees - cases_expecte
                if manque: 
                    print(f"   Cases manquantes: {sorted(list(manque))}")
                if extra:
                    print(f"   Cases supplémentaires (non nécessaires): {sorted(list(extra))}")
                    est_complete = False
        elif num_vars == 0 and solution_a_verif:
            print("\nAvertissement : le problème n'a pas de variables, mais le dictionnaire de solutions n'est pas vide.")
            solution_a_verif = {}


        if not est_complete and num_vars > 0:
            print("Impossible de continuer avec une solution incomplete/non valide.")
            sys.exit(1)


    z3_vars = {}
    if num_vars > 0:
        for i in range(1, num_vars+1):
            z3_vars[i]=z3.Bool(f'x_{i}')

        if clauses:
            for clause_num, clause in enumerate(clauses):
                z3_literaux= []
                valid_clause=True
                for literale in clause:
                    var_index=abs(literale)
                    if var_index == 0 or var_index > num_vars:
                        print(f"Erreur: index de variable {literale} non valide (le maximum est {num_vars}) dans la clause {clause_num+1} : {clause}")
                        valid_clause = False
                        break
                    #ajoutant variable a sat solver
                    z3_var=z3_vars[var_index]
                    z3_literaux.append(z3_var if literale > 0 else z3.Not(z3_var))

                if valid_clause and z3_literaux:
                    z3_inst.add(z3.Or(z3_literaux))
                elif not valid_clause:
                    print(f"Clause {clause_num+1} ignorée en raison d'un index non valide.")
        else:
            print("Aucune clause trouvée dans DIMACS à ajouter.")


        return z3_vars, num_vars


def ajouter_var(z3_inst:z3.Solver, solution_a_verif:dict, num_vars:int, z3_vars:dict):
    """
    on ajoute les variables dans la dict "solution_a_verif" au sat solveur
    """

    if num_vars > 0:
        if solution_a_verif:
            solution_constraints = []
            for i in range(1, num_vars + 1):
                value = True if solution_a_verif[i] == 1 else False
                solution_constraints.append(z3_vars[i] == value)
                z3_inst.add(solution_constraints)
        else:
            print("Pas de assignations")
    



def valider(solution_a_verif:dict):
    if solution_a_verif is not None:
        try:
            fichier_dimacs=["regle1.dimacs", "regle2.dimacs", "regle3.dimacs"]
            res = {i:0 for i in range(1, len(fichier_dimacs)+1)}
            num_res=1
            for fichier in fichier_dimacs:
                s=z3.Solver()
                z3_vars, num_vars=ajouter_dimacs(fichier, solution_a_verif, s)
                ajouter_var(s, solution_a_verif, num_vars, z3_vars)
                result = s.check()

                #print(s)
                if result == z3.sat:
                    print("-" * len("Conclusion: Solution donnée est correcte"))
                    print(f"Fichier: {fichier}")
                    print("Résultat: SAT")
                    print("Conclusion: Solution donnée est correcte")
                    print("-" * len("Conclusion: Solution donnée est correcte"))
                    #print(num_res)
                    res[num_res]=1
                elif result == z3.unsat:
                    print("-" * len("Conclusion: Solution donnée est incorrecte"))
                    print(f"Fichier: {fichier}")
                    print("Résultat: UNSAT")
                    print("Conclusion: Solution donnée est incorrecte")
                    print("-" * len("Conclusion: Solution donnée est incorrecte"))
                num_res+=1
            for key in res:
                if res[key]!=1:
                    print(f"CONTRAINTE {key} non satisfaite, veuillez réessayer")


        except Exception as e:
            print(f"\nUne erreur inattendue s'est produite pendant le processus: {e}")
            sys.exit(1)


    else:
        fichier_dimacs=["regle1.dimacs", "regle2.dimacs", "regle3.dimacs"]
        s = z3.Solver()
        for fichier in fichier_dimacs:
            ajouter_dimacs(fichier, None, s)
        
        if s.check() ==z3.sat :
            print("\nL'ensemble de clauses est satisfaisable")
            print("\nUne modele proposée:")
            print(s.model())
        else :
            print("L'ensemble de clauses est insatisfaisable")

def lire_n():
    n=int(input("Entrez une taille de table pour la table Takuzu de taille n * n \n (la valeur n doit être paire et plus grande que 4) "))
    while n%2!=0 or n<4:
        n=int(input("Entrez une taille de table pour la table Takuzu de taille n * n \n (la valeur n doit être paire et plus grande que 4) "))
    return n



"""
Options:
-f --fichier
    liser solution d'une fichier
-c --creer-dimacs
    creer des fichier dimacs, besoin d'aussi de la taille de la table 
-i --input
    liser solution du clavier 


"""
if __name__ == "__main__":
    n=0
    for i in range(1, len(sys.argv)):
        if sys.argv[i] == "-f" or sys.argv[i] == "--fichier":
            if i+1==len(sys.argv):
                print("Error, nom de fichier manquante")
                sys.exit(1)
            solution_a_verif, num_vars=liser_fichier_test(sys.argv[i+1])
            #print(solution_a_verif)
            creer_dimacs(int(math.sqrt(num_vars)))
            valider(solution_a_verif)
            sys.exit(0)
        elif sys.argv[i] == "-c" or sys.argv[i]=="--creer-dimacs":
            n=0
            if (i+1==len(sys.argv) or not str.isdigit(sys.argv[i+1])): 
                n=lire_n()
            else :
                n=int(sys.argv[i+1])
            #print(n)
            creer_dimacs(n) 
            valider(None)
            sys.exit(0)
        elif sys.argv[i] == "-i" or sys.argv[i]=="--input":
            if not (i+1==len(sys.argv)):
                print("Error, utilsier option -f ou --fichier pour liser des fichier de test")
                sys.exit(1)
            solution_a_verif,num_vars=liser_fichier_test(None)
            #print(solution_a_verif)
            creer_dimacs(int(math.sqrt(num_vars)))
            valider(solution_a_verif)
            sys.exit(0)
        elif sys.argv[i] == "-h" or sys.argv[i]=="--help":
            print("""
            Options:
            -f --fichier [nom_fichier]
                liser solution d'une fichier
            -c --creer-dimacs [taille_tab]
                creer des fichier dimacs, besoin d'aussi de la taille de la table (optionnel)
            -i --input
                liser solution du clavier 
            """)
            sys.exit(0)
        else:
              print("Erreur, option fournie inconnue")
              sys.exit(1)
    
    #option de base: -h --help
    print("""
            Options:
            -f --fichier [nom_fichier]
                liser solution d'une fichier
            -c --creer-dimacs [taille_tab]
                creer des fichier dimacs, besoin d'aussi de la taille de la table (optionnel)
            -i --input
                liser solution du clavier 
            -h --help
                afficher cette texte d'aide
    """)
    sys.exit(0)


