<h1 style="text-align:center">COMPTE RENDU PROJET INF402</h1>

<h3 style="text-align:center">INM-3 GROUPE B</h3>

<p style="text-align:center">Boldizsár Paller  <br> 
Belaid Tellab  <br>
Ali Zohdi</p>

# Introduction au problème choisi

Le problème que nous avons choisi est le **Takuzu**, également connu sous les noms de Binario ou Binaire. Il s'agit d'un jeu qui se joue sur une grille carrée de dimension $( n \times n )$, où $ n \in 2*\mathbb{N} $, $ n \geq 4$. Le joueur doit placer les valeurs 0 ou 1 dans les cases de la grille afin de résoudre le puzzle.

Le jeu a les 3 règles suivantes :

**Règle 1** <a name="regle1"></a>

-     Chaque ligne et chaque colonne doivent contenir le même nombre de 0 et de 1.

**Règle 2** <a name="regle2"></a>

- Il ne doit pas y avoir plus de deux chiffres identiques consécutifs, ni horizontalement ni verticalement.

**Règle 3** <a name="regle3"></a>

- Les lignes et les colonnes ne doivent pas se répéter dans la grille.

## Exemples

### 1.

$$
\begin{array}{c c c}
    0 & 1 & 1 & 0 \\
    1 & 0 & 0 & 1 \\
    0 & 0 & 1 & 1 \\
   1 & 1 & 0 & 0 \\
\end{array}
$$

solution correcte

### 2.

$$
\begin{array}{c c c}
    1 & 1 & 0 & 0 \\
    1 & 0 & 0 & 1 \\
    0 & 0 & 1 & 1 \\
   1 & 1 & 0 & 0 \\
\end{array}
$$

solution incorrecte, ([règle 3](#regle3)) dans la première et la dernière ligne, ([règle 1](#regle1)) dans la première colonne

### 3.

$$
\begin{array}{c c c}
    1 & 1 & 1 & 0 \\
    0 & 1 & 0 & 1 \\
    0 & 0 & 1 & 1 \\
   1 & 1 & 0 & 0 \\
\end{array}
$$

solution incorrecte ([règle 1](#regle1)) et ([règle 2](#regle2)) dans la première ligne

# Formalisation des règles en logique propositionnelle

## [Règle 1](#regle1)

Dans le Takuzu, pour une grille $n \times n$ (avec $n$ pair), chaque ligne et chaque colonne doivent contenir exactement $n/2$ cases de 1 et $n/2$ cases de 0.  
Pour garantir cette règle, il faut que pour toutes les combinaisons possibles de $\frac{n}{2} + 1$ cases, il doit toujours y avoir au moins un 0 si les autres sont des 1, et inversement. Cette contrainte empêche un déséquilibre et assure la validité des grilles de Takuzu.

## Formalisation logique

Pour exprimer ces contraintes en logique propositionnelle, on utilise une variable $x_{i,j}$ qui représente la valeur d'une case à la position $(i,j)$ dans la grille $n \times n$.

- Si $x_{i,j}$, alors la case contient un **1**.
- Si $\neg x_{i,j}$, alors la case contient un **0**.

### Contrainte sur les lignes

Dans chaque ligne $i$, toute combinaison de $n/2+1$ cases identiques est interdite :

- Interdiction d'avoir $n/2+1$ cases contenant uniquement des 1 :
  
  $$
  \bigwedge_{1 \leq j_1 < j_2 < ... < j_{(n/2+1)} \leq n} (\neg x_{i,j_1} \vee \neg x_{i,j_2} \vee ... \vee \neg x_{i,j_{(n/2+1)}})
  $$

- Interdiction d'avoir $n/2+1$ cases contenant uniquement des 0 :
  
  $$
  \bigwedge_{1 \leq j_1 < j_2 < ... < j_{(n/2+1)} \leq n} (x_{i,j_1} \vee x_{i,j_2} \vee ... \vee x_{i,j_{(n/2+1)}})
  $$

### Contrainte sur les colonnes

Dans chaque colonne $j$, toute combinaison de $n/2+1$ cases identiques est interdite :

- Interdiction d'avoir $n/2+1$ cases contenant uniquement des 0 :
  
  $$
  \bigwedge_{1 \leq i_1 < i_2 < ... < i_{(n/2+1)} \leq n} (\neg x_{i_1,j} \vee \neg x_{i_2,j} \vee ... \vee \neg x_{i_{(n/2+1)},j})
  $$

- Interdiction d'avoir $n/2+1$ cases contenant uniquement des 1 :
  
  $$
  \bigwedge_{1 \leq i_1 < i_2 < ... < i_{(n/2+1)} \leq n} (x_{i_1,j} \vee x_{i_2,j} \vee ... \vee x_{i_{(n/2+1)},j})
  $$

## **Exemple sur une grille $4*4$**

### _Empêcher d’avoir trop de "0" dans une ligne_

Dans une grille de taille $4 \times 4$, chaque ligne doit contenir exactement 2 zéros et 2 uns. Cela signifie qu’on ne peut jamais avoir trois ou quatre 0 dans la même ligne.
Donc, pour toutes les combinaisons possibles de $\frac{n}{2} + 1$ cases (ici, 3 dans notre exemple), il faut garantir qu’au moins une case contient un 1.

Cela s’écrit sous forme de clauses logiques :

$$
(x_{1,1} \vee x_{1,2} \vee x_{1,3}), \ (x_{1,1} \vee x_{1,2} \vee x_{1,4}), \\
(x_{1,1} \vee x_{1,3} \vee x_{1,4}), \  (x_{1,2} \vee x_{1,3} \vee x_{1,4}), \\
(\neg x_{1,1} \vee  \neg x_{1,2} \vee \neg x_{1,3}), \ (\neg x_{1,1} \vee  \neg x_{1,2} \vee \neg x_{1,4}), \\
(\neg x_{1,1} \vee \neg x_{1,3} \vee \neg x_{1,4}), \  (\neg x_{1,2} \vee \neg x_{1,3} \vee \neg x_{1,4})
$$

**_Exemple valide_** : 1010

$x_{1,1} = 1$, $x_{1,2} = 0$, $x_{1,3} = 1$, $x_{1,4} = 0$

**toutes les clauses sont satisfaites**.

**_Exemple non valide_** : 0010

$x_{1,1} = 0$, $x_{1,2} = 0$, $x_{1,3} = 1$, $x_{1,4} = 0$

**la clause : $(x_{1,1} \vee x_{1,2} \vee x_{1,4})$ n'est pas satisfaite.**

### Nombre de clauses

- $\binom{n}{n/2+1}$ - on sélectione chaque possible vecteur composée de $n/2+1$ éléments

- $\binom{n}{n/2+1}*2$ - on fait l'étape pour des uns et des zéros

- $(\binom{n}{n/2+1}*2*n)*2$ - on fait la sélection pour chaque n ligne / n colonne

$$
\binom{n}{n/2+1}*n*4
$$

## [Règle 2](#regle2)

### La règle pour chaque ligne

pour chaque ligne avec $j \in [1, n-2], \ j\in \N$, on a

$$
\lnot( \ (x_{i, j} \land x_{i, j+1} \land x_{i, j+2}) \ \lor \ (\lnot x_{i, j} \land \lnot x_{i, j+1} \land \lnot x_{i, j+2} ))


$$

distribuant la négation, on trouve la forme en **FNC**

$$
(\lnot x_{i, j} \lor \lnot x_{i, j+1} \lor \lnot x_{i, j+2}) \ \land \ (x_{i, j} \lor x_{i, j+1} \lor x_{i, j+2} )
$$

### La règle pour chaque colonne

pour chaque colonne avec $i \in [1, n-2], \ i\in \N $, on a

$$
(x_{i, j} \land x_{i+1, j} \land x_{i+2, j}) \ \lor \ (\lnot x_{i, j} \land \lnot x_{i+1, j} \land \lnot x_{i+2, j} ) \ )
$$

on procède de même manière que pour chaque ligne et on trouve la forme en **FNC**

$$
(\lnot x_{i, j} \lor \lnot x_{i+1, j} \lor \lnot x_{i+2, j}) \ \land \ (x_{i, j} \lor x_{i+1, j} \lor x_{i+2, j} )
$$

## La règle généralisée

pour un tableau de taille $n*n$, la règle générale s'écrit comme suit

$$
(\land_{i=1}^{n} ( \land_{j=1}^{n-2} \ ( \ (\lnot x_{i, j} \lor \lnot x_{i, j+1} \lor \lnot x_{i, j+2}) \ \land \ (x_{i, j} \lor x_{i, j+1} \lor x_{i, j+2} )\ ) \ ) \ ) \ \land \\ (\land_{j=1}^{n} ( \land_{i=1}^{n-2} \ ( \ (\lnot x_{i, j} \lor \lnot x_{i+1, j} \lor \lnot x_{i+2, j}) \ \land \ (x_{i, j} \lor x_{i+1, j} \lor x_{i+2, j} )\ ) \ ) \ )


$$

on vérifie chaque ligne et après on vérifie chaque colonne

### Visualisation

<img title="" src="file:///home/boldi/snap/marktext/9/.config/marktext/images/2025-03-01-22-55-31-Takuzu_solved_grid.svg_1740846015379_0.png" alt="" data-align="center" width="275">

étapes de vérification (exemple pour la première ligne et la première colonne)

### Nombre de clauses

- $n*(n-2)* 2$ - pour chaque $n$ conjonction on a $(n-2)*2$ clauses

- $n*(n-2)*2*2$ - on fait l'étape précédent pour chaque ligne/colonne

$$
n*(n-2)*4
$$

## [Règle 3](#regle3)

Dans le Takuzu, on ne peut pas avoir deux lignes ou deux colonnes identiques, donc il faut qu’au moins une case doit être différente entre deux lignes ou deux colonnes.

## Exemple sur une grille $4 \times 4$

Considérons la matrice suivante :

$$
\begin{bmatrix}
x_{11} & x_{12} & x_{13} & x_{14} \\
x_{21} & x_{22} & x_{23} & x_{24} \\
x_{31} & x_{32} & x_{33} & x_{34} \\
x_{41} & x_{42} & x_{43} & x_{44} \\
\end{bmatrix}
$$

Si on prend les deux premières lignes, au moins une case doit être différente. Par exemple, si $x_{11} = 0$, alors $x_{21}$ doit être égal à $1$ (et inversement).  
On traduit cette contrainte par :

$$
( \neg x_{11} \wedge x_{21} ) \vee ( \neg x_{12} \wedge  x_{22} ) \vee ( \neg x_{13} \wedge x_{23} ) \vee ( \neg x_{14} \wedge x_{24} )
$$

$$
\vee (  x_{11} \wedge \neg x_{21} ) \vee (  x_{12} \wedge \neg x_{22} ) \vee (  x_{13} \wedge \neg x_{23} ) \vee (  x_{14} \wedge \neg x_{24} )
$$

Généralisé sur toutes les lignes, cela devient :

$$
\bigvee_{k=1}^{4} \left( \neg x_{1k} \wedge  x_{2k} \right) \vee \left(  x_{1k} \wedge  \neg x_{2k} \right)
$$

(Pareil pour les colonnes)

## Les règles généralisées

### La règle pour les lignes

On considère deux lignes $i_1$ et $i_2$ telles que $i_1 \neq i_2$ , avec une grille de taille $n$ .  
Au moins une case $k$ doit être différente entre ces deux lignes :

$$
\bigvee_{k=1}^{n} \left( x_{i_1,k} \wedge \neg x_{i_2,k} \right) \vee \left( \neg x_{i_1,k} \wedge x_{i_2,k} \right)
$$

**transformation en FNC :** Distribuer les disjonctions sur les conjonctions :

$$
\left( x_{i_1,k} \vee \neg x_{i_1,k} \right) \wedge \left( x_{i_1,k} \vee x_{i_2,k} \right) \wedge \left( \neg x_{i_2,k} \vee \neg x_{i_1,k} \right) \wedge \left( \neg x_{i_2,k} \vee x_{i_2,k} \right)
$$

**Simplifier les termes tautologiques :**

$$
\left( x_{i_1,k} \vee \neg x_{i_1,k} \right) \wedge \left( \neg x_{i_2,k} \vee x_{i_2,k} \right)
$$

**Resultat final :** appliquer cette contrainte a toutes les paires de lignes

$$
\bigwedge_{1 \leq i_1 < i_2 \leq n} \left( \bigvee_{k=1}^{n} \left( \left( x_{i_1,k} \vee x_{i_2,k} \right) \wedge  \left( \neg x_{i_1,k} \vee \neg x_{i_2,k} \right) \right) \right)
$$

### La règle pour les colonnes :

Pareil pour deux colonnes $j_1$ et $j_2$ , au moins une case $k$ doit être différente :

$$
\bigvee_{k=1}^{n} \left( x_{k,j_1} \wedge \neg x_{k,j_2} \right) \vee \left( \neg x_{k,j_1} \wedge x_{k,j_2} \right)
$$

**transformation en FNC** : Distribuer les disjonctions sur les conjonctions :

$$
\bigwedge_{1 \leq j_1 < j_2 \leq n} \left( \bigvee_{k=1}^{n} \left( \left( x_{k,j_1} \vee x_{k,j_2} \right) \wedge \left( \neg x_{k,j_1} \vee \neg x_{k,j_2} \right) \right)  \right)
$$

### Contrainte d'unicité des lignes et des colonnes :

La formule fusionnée est la suivante :

$$
\bigwedge_{1 \leq i_1 < i_2 \leq n} \left( \bigvee_{k=1}^{n} \left( \left( x_{i_1,k} \vee x_{i_2,k} \right) \wedge  \left( \neg x_{i_1,k} \vee \neg x_{i_2,k} \right) \right) \right)
$$

$$
\wedge \bigwedge_{1 \leq j_1 < j_2 \leq n} \left( \bigvee_{k=1}^{n} \left( \left( x_{k,j_1} \vee x_{k,j_2} \right) \wedge \left( \neg x_{k,j_1} \vee \neg x_{k,j_2} \right) \right)  \right)
$$

Mais cette forme n'est pas (encore) en FNC. Ainsi, pour chaque table, nous devons développer la partie intérieure en une forme qui est une FNC. Nous commençons par décrire la relation que nous utilisons pour effectuer ce développement :

**Tout d'abord**, nous définissons la notation utilisée. La formule

$$
\left( x_{i_1,k} \vee x_{i_2,k} \right) \wedge \left( \neg x_{i_1,k} \vee \neg x_{i_2,k} \right)
$$

est équivalente à un "ou exclusif" (noté $\oplus$), donc la formule précédente devient

$$
x_{i_1,k} \oplus x_{i_2,k}
$$

Pour la conversion en FNC, nous utiliserons la méthode basée sur la table de vérité pour notre objectif (nous prendrons les cas où la formule finale est fausse et sélectionnerons les variables correspondantes). Pour présenter l'intuition derrière notre méthode, nous commencerons avec le cas de base sans aucune disjonction (nous introduisons de nouvelles variables à des fins de démonstration avec un indice unifié).

**Cas de base (aucune disjonction)**

$x_1 \oplus x_2$

| $x_1$ | $x_2$ | $x_1 \oplus x_2$ |
| ----- | ----- | ---------------- |
| 0     | 0     | 0                |
| 0     | 1     | 1                |
| 1     | 0     | 1                |
| 1     | 1     | 0                |

$(x_1 \lor x_2) \land (\neg x_1 \lor \neg x_2)$

**Une disjonction**

$x_1 \oplus x_2 \lor x_3 \oplus x_4$

| $x₁$ | $x₂$ | $x₃$ | $x₄$ | $x₁ ⊕ x₂$ | $x₃ ⊕ x₄$ | $(x₁ ⊕ x₂) ∨ (x₃ ⊕ x₄)$ |
| ---- | ---- | ---- | ---- | --------- | --------- | ----------------------- |
| 0    | 0    | 0    | 0    | 0         | 0         | 0                       |
| 0    | 0    | 0    | 1    | 0         | 1         | 1                       |
| 0    | 0    | 1    | 0    | 0         | 1         | 1                       |
| 0    | 0    | 1    | 1    | 0         | 0         | 0                       |
| 0    | 1    | 0    | 0    | 1         | 0         | 1                       |
| 0    | 1    | 0    | 1    | 1         | 1         | 1                       |
| 0    | 1    | 1    | 0    | 1         | 1         | 1                       |
| 0    | 1    | 1    | 1    | 1         | 0         | 1                       |
| 1    | 0    | 0    | 0    | 1         | 0         | 1                       |
| 1    | 0    | 0    | 1    | 1         | 1         | 1                       |
| 1    | 0    | 1    | 0    | 1         | 1         | 1                       |
| 1    | 0    | 1    | 1    | 1         | 0         | 1                       |
| 1    | 1    | 0    | 0    | 0         | 0         | 0                       |
| 1    | 1    | 0    | 1    | 0         | 1         | 1                       |
| 1    | 1    | 1    | 0    | 0         | 1         | 1                       |
| 1    | 1    | 1    | 1    | 0         | 0         | 0                       |

$$
(x_1 \vee x_2 \vee x_3 \vee x_4) \wedge (x_1 \vee x_2 \vee \neg x_3 \vee \neg x_4) \wedge \\ (\neg x_1 \vee \neg x_2 \vee x_3 \vee x_4) \wedge (\neg x_1 \vee \neg x_2 \vee \neg x_3 \vee \neg x_4)
$$

Ici, nous déduisons notre hypothèse de récurrence. Pour la conversion en FNC, nous savons que notre résultat final est faux si et seulement si les valeurs comparées sont soit toutes les deux égales à 0, soit toutes les deux égales à 1. Donc les vecteurs qui satisferont cette condition seront toujours des vecteurs composés de 00 et de 11. Pour le cas précédent, il s'agit de 0000, 0011, 1100, 1111. Les 0 et les 1 peuvent être fusionnés en un seul 0 et 1 respectivement, pour décrire tous les cas possibles où la forme finale est fausse.

#### Formalisation

- **Construction pour les combinaisons de lignes**
  
  Pour deux lignes $i_1$ et $i_2$ d'un tableau de taille $n$, l'idée est de considérer leur égalité à travers toutes les colonnes. Pour chaque position $k$ (allant de $1$ à $n$), la condition $x_{i_1,k} \oplus x_{i_2,k}$ est fausse exactement lorsque :
  
  - $(x_{i_1,k} = 0)$ et $(x_{i_2,k} = 0)$, ou bien
  - $(x_{i_1,k} = 1)$ et $(x_{i_2,k} = 1)$.
  
  Ainsi, en énumérant toutes les valuations fausses possibles $v_i = (v_1, v_2, \dots, v_n) \in \{0,1\}^n$ pour lesquelles les deux lignes auraient exactement la même affectation, nous voulons interdire chacune d'elles.
  
  Pour chaque couple $(i_1,i_2)$ et chaque vecteur $v_i \in \{0,1\}^n$, on définit la clause :
  
  $$
  C_{i_1,i_2,v_i} = \bigvee_{k=1}^{n} f_{i_1,i_2,k}(v_{i_k})
  $$
  
  où la fonction

$$
f_{i_1,i_2,k}(v_{i_k}) =
\begin{cases}
\quad x_{i_1,k} \vee x_{i_2,k}, & \text{si } v_{i_k} = 0, \\
\quad \neg x_{i_1,k} \vee \neg x_{i_2,k}, & \text{si } v_{i_k} = 1.
\end{cases}
$$

- **Extension aux colonnes**
  
  La même méthode s'applique aux colonnes. Pour chaque paire de colonnes, une clause analogue est ajoutée pour interdire que deux colonnes aient exactement le même motif.
  
  #### Formule finale
  
  $$
  \bigwedge_{1 \leq i_1 < i_2 \leq n} \left( \bigwedge_{i=1}^{2^n} 
C_{i_1,i_2,v_i} \right) \\ \wedge \bigwedge_{1 \leq j_1 < j_2 \leq n} \left( \bigwedge_{i=1}^{2^n} 
C_{j_1,j_2,v_i} \right)
  $$

### Nombre de clauses

- $2*\binom{n}{2}$ - sélectionne chaque combinaison des lignes colonnes

- $2^{n}$ - nombres de clauses apres developement de la partie intérieure pour la variable de remplacement $v_i$

$$
\binom{n}{2}*2^{n+1}
$$

## Implémentation en code

Le code de ce projet a été implémenté en Python (version 3.12.3). Le solveur sat utilisé était **z3** de Microsoft. Le répertoire du projet contient plusieurs fichiers programme. Le programme principal, appelé `main.py`, utilise le terminal comme interface homme-machine. Il propose plusieurs options accessibles via l'option `-h` ou `--help`.

```
➜ python3 main.py --help

            Options:
            -f --fichier [nom_fichier]
                liser solution d'une fichier
            -c --creer-dimacs [taille_tab]
                creer des fichier dimacs, besoin d'aussi de la taille de la table (optionnel)
            -i --input
                liser solution du clavier 

```

#### Exemples d'utilisation

##### Création des fichiers DIMACS (et proposant une solution)

```
➜ python3 main.py --creer-dimacs 
Entrez une taille de table pour la table Takuzu de taille n * n 
 (la valeur n doit être paire et plus grande que 4) 4
Fichier DIMACS généré et écrit sur regle1.dimacs.
Fichier DIMACS généré et écrit sur regle2.dimacs.
Fichier DIMACS généré et écrit sur regle3.dimacs.

L'ensemble de clauses est satisfaisable

Une modele proposée:
[v_2 = True,
 v_6 = False,
 v_15 = False,
 v_16 = False,
 v_7 = True,
 v_10 = False,
 v_11 = True,
 v_9 = True,
 v_13 = True,
 v_4 = True,
 v_12 = False,
 v_1 = False,
 v_3 = False,
 v_5 = False,
 v_8 = True,
 v_14 = True]

```

##### Lecture d'une solution d'une fichier

```
➜ cat Tests/Test1_correcte_4x4.txt 
0 1 1 0
1 0 0 1
0 0 1 1
1 1 0 0                                                                                                                                
➜ python3 main.py --fichier Tests/Test1_correcte_4x4.txt 
Fichier DIMACS généré et écrit sur regle1.dimacs.
Fichier DIMACS généré et écrit sur regle2.dimacs.
Fichier DIMACS généré et écrit sur regle3.dimacs.
----------------------------------------
Fichier: regle1.dimacs
Résultat: SAT
Conclusion: Solution donnée est correcte
----------------------------------------
----------------------------------------
Fichier: regle2.dimacs
Résultat: SAT
Conclusion: Solution donnée est correcte
----------------------------------------
----------------------------------------
Fichier: regle3.dimacs
Résultat: SAT
Conclusion: Solution donnée est correcte
----------------------------------------

```

##### Prenant l'entrée de l'utilisateur

```
➜ python3 main.py --input   
1 1 1 1
1 1 1 1
1 1 1 1
1 1 1 1
Fichier DIMACS généré et écrit sur regle1.dimacs.
Fichier DIMACS généré et écrit sur regle2.dimacs.
Fichier DIMACS généré et écrit sur regle3.dimacs.
------------------------------------------
Fichier: regle1.dimacs
Résultat: UNSAT
Conclusion: Solution donnée est incorrecte
------------------------------------------
------------------------------------------
Fichier: regle2.dimacs
Résultat: UNSAT
Conclusion: Solution donnée est incorrecte
------------------------------------------
------------------------------------------
Fichier: regle3.dimacs
Résultat: UNSAT
Conclusion: Solution donnée est incorrecte
------------------------------------------
CONTRAINTE 1 non satisfaite, veuillez réessayer
CONTRAINTE 2 non satisfaite, veuillez réessayer
CONTRAINTE 3 non satisfaite, veuillez réessayer

```

Il existe également la possibilité de résoudre le jeu en utilisant l'interface utilisateur graphique, accessible en exécutant `python3 jouer_takuzu.py`.
