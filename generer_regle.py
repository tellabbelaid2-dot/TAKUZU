import math
from itertools import *

def indice_tab(i:int, j:int, n:int):
    """
    convertit les indices 2D en 1D
    """
    return (i - 1) * n + j 


def generate_dimacs_regle_1(n:int):
        """
        génère la chaîne dimacs pour la première règle du problème de Takuzu 
        (même nombre de 1 que de 0)
        """
        k=int(n/2+1)
        clauses=[]
        
        #chaque ligne
        for i in range(1, n+1):
            l_pos=list(range(indice_tab(i,1,n), indice_tab(i,n,n)+1))
            l_neg=list(range(-indice_tab(i,n,n), -indice_tab(i,1,n)+1))
            clauses.extend(combinations(l_pos, k))
            clauses.extend(combinations(l_neg, k))
        
        
        
        #chaque colonne
        for j in range(1, n+1):
            l_pos=list(range(indice_tab(1,j,n), indice_tab(n,j,n)+1, n)) #distance entre chaque élément verticallement est n
            l_neg=list(range(-indice_tab(n,j,n), -indice_tab(1,j,n)+1, n))
            clauses.extend(combinations(l_pos, k))
            clauses.extend(combinations(l_neg, k))
        
        num_vars=n*n
        num_clauses=int(((math.factorial(n)/(math.factorial(k)*math.factorial(n-k)))*n)*4) #((n!/(k!(n-k!)))*n)*4
        dimacs = f"p cnf {num_vars} {num_clauses}\n"
        #count_clause=0
        for clause in clauses:
            #count_clause+=1
            dimacs += " ".join(map(str, clause)) + " 0\n"
        #print(f"Real number of clause={count_clause}")
        return dimacs



def generate_dimacs_regle_2(n:int):
    """
    génère la chaîne dimacs pour la deuxième règle du problème de Takuzu 
    (pas de trois 1 ou 0 consécutifs)
    """
    clauses = []

    for i in range(1, n + 1):
        for j in range(1, n - 1):
            #non 3 faux l'un apres l'autre
            clauses.append([-indice_tab(i,j,n), -indice_tab(i,j+1,n), -indice_tab(i,j+2,n)])
            #non 3 vraies l'un apres l'autre
            clauses.append([indice_tab(i,j,n), indice_tab(i,j+1,n), indice_tab(i,j+2,n)])

    for j in range(1, n+1):
        for i in range(1, n - 1):
            clauses.append([-indice_tab(i,j,n), -indice_tab(i+1,j,n), -indice_tab(i+2,j,n)])
            clauses.append([indice_tab(i,j,n), indice_tab(i+1,j,n), indice_tab(i+2,j,n)])

    num_vars=n*n
    num_clauses=n*(n-2)*4

    dimacs = f"p cnf {num_vars} {num_clauses}\n"
    for clause in clauses:
        dimacs += " ".join(map(str, clause)) + " 0\n"
    return dimacs



def generate_dimacs_regle_3(n:int):
    """
    génère la chaîne dimacs pour la troisième  règle du problème de Takuzu 
    (pas de ligne/colonne identique)
    """
    clauses=[]

    #chaque combinaison des ligne1, ligne2 (1,2), (1,3)... (colonnes reste le meme)
    for i1, i2 in combinations(range(1, n+1), 2):
        #pour chaque v_i (v_i remplace 00 et 11 par 0 et 1 respectivement)
        for v in product([0, 1], repeat=n):
            clause=[]
            for k in range(1, n+1):
                if not v[k-1]: #xi_1k = 0 et  xi_2k = 0
                    clause.append(indice_tab(i1, k, n))
                    clause.append(indice_tab(i2, k, n))
                else:  #xi_1k = 1 et  xi_2k = 1
                    clause.append(-indice_tab(i1, k, n))
                    clause.append(-indice_tab(i2, k, n))
            clauses.append(clause)
        
    
    
    #chaque combinaision des colonne1,colonne2 (1,2), (1,3)... (ligne reste le meme)
    for j1, j2 in combinations(range(1, n+1), 2):
        #pour chaque v_i (v_i remplace 00 et 11 par 0 et 1 respectivement)
        for v in product([0, 1], repeat=n):
            clause=[]
            for k in range(1, n+1):
                if not v[k-1]: #xkj_1 = 0 et xkj_2 = 0
                    clause.append(indice_tab(k, j1, n))
                    clause.append(indice_tab(k, j2, n))
                else: #xkj_1 = 1 et xkj_2 = 1
                    clause.append(-indice_tab(k, j1, n))
                    clause.append(-indice_tab(k, j2, n))
            clauses.append(clause)
    
    #Chaine DIMACS
    num_clauses=math.factorial(n)/(2*math.factorial(n-2))*2**(n+1)
    num_vars=n*n 
    dimacs = f"p cnf {num_vars} {num_clauses}\n"
    for clause in clauses:
        dimacs+=" ".join(map(str, clause)) + " 0\n"
    return dimacs
