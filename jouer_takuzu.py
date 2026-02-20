import tkinter as tk
from tkinter import messagebox
from z3 import * 
from creer_dimacs import creer_dimacs
from main import *

class TakuzuInterface:
    def __init__(self, root):
        self.root = root                                #la fenetre principale 
        self.root.title("Takuzu")
        self.taille_grille = tk.IntVar(value=4)
        self.difficulty = tk.StringVar(value="Facile") 
        self.cells = {}                       # dictionnaire pour stocker les cellules de la grille
        self.CreerInterface()                 # creation de l'interface graphique
        self.button_verifier=None             # button verifier
        self.button_resoudre=None             # button resoudre

    def CreerInterface(self):
                    #Creation de l'interface graphique
        tk.Label(self.root, text="Entrer la taille de la grille (paire ≥ 4) :").pack(pady=5)
        tk.Entry(self.root, textvariable=self.taille_grille).pack(pady=(0,20)) 
        tk.Button(self.root, text="Creer Grille", command=self.generer_grille).pack(pady=5)

        tk.Label(self.root, text="Choisir un niveau de difficulté :").pack()
        difficultes = ["Facile", "Moyenne", "Difficile"]
        for diff in difficultes:
            tk.Radiobutton(self.root, text=diff, variable=self.difficulty, value=diff).pack() #Boutons radio pour choisir la difficulte

        self.canvas = tk.Frame(self.root)  # zone pour afficher la grille
        self.canvas.pack(pady=20)

        

        root.geometry("900x900")

    def resoudre_grille(self):
        n = self.taille_grille.get() #recuperer la taille de la grille 
        s = Solver()       # creer un solver z3

        z3_vars = {}           # dictionnaire pour stocker les variables z3
        for fichier in  ["regle1.dimacs", "regle2.dimacs", "regle3.dimacs"]:  # lire les fichiers de regles
            z3_vars, _ = ajouter_dimacs(fichier, z3_vars, s)        # ajouter les regles au solver

            for (i, j), val in self.grille_initiale.items():  # Parcourir les cases initiales de la grille
                indice = i * n + j + 1
                if val == "1":
                    s.add(z3_vars[indice] == True)  # ajouter la contrainte pour la valeur 1
                elif val == "0":
                    s.add(z3_vars[indice] == False)  # ajouter la contrainte pour la valeur 0

            if s.check() == sat:        # Verifier si le probleme est satisfiable
                model = s.model()       # Recuperer la solution du modele 
                for i in range(n):
                    for j in range(n):
                        indice = i * n + j + 1
                        value = model.evaluate(z3_vars[indice])   # evaluer la valeur de la variable
                        cell = self.cells[(i, j)]   # Trouver la cellule correspondante
                        cell.config(state="normal")  # Rendre la cellule modifiable
                        cell.delete(0, tk.END)    # effacer le contenu de la cellule
                        cell.insert(0, "1" if value else "0")  # Inserer la valeur dans la cellule
                        cell.config(state="disabled", disabledbackground="#90EE90")  # Rendre la cellule non modifiable 
            else:
                messagebox.showerror("Erreur", "Aucune solution trouvée.")

    def generer_grille(self):
            n = self.taille_grille.get()   # Recuperer la taille de la grille
            niveau = self.difficulty.get() # Recuperer le niveau de difficulte

            if n < 4 or n % 2 != 0:
                messagebox.showerror("Erreur", "la taille doit etre un nombre pair superieur ou egal a 4")
                return 
            creer_dimacs(n)   # creer les fichiers DIMACS pour la grille

                    #initialisations des grilles 
            if n == 4:
                if niveau == "Facile":
                    self.grille_initiale = {(0, 0): "1", (0, 1): "0", (1, 2): "1"}
                elif niveau == "Moyenne":
                    self.grille_initiale = {(0, 0): "1", (2, 2): "0"}
                elif niveau == "Difficile":
                    self.grille_initiale = {(1, 1): "0"}

            elif n == 6:
                if niveau == "Facile":
                    self.grille_initiale = {(0, 1): "1",(0, 4): "1", (0, 5): "0", (1, 2): "0",(1, 5): "1", (2, 0): "1",
                    (2, 1): "1",(2, 3): "0", (2, 4): "1", (3, 2): "1", (3, 4): "1", (4, 0): "0", (4, 4): "0", (4, 5): "1",
                    (5, 2): "1", (5, 3): "1"}
                elif niveau == "Moyenne":
                    self.grille_initiale = {(0, 1): "0",(0, 4): "0", (1, 1): "0",(1, 2): "0", (3, 0): "1",(3, 2): "0"
                                            ,(4, 0): "1",(4, 4): "0",(5, 2): "0"}
                elif niveau == "Difficile":
                    self.grille_initiale = {(0, 1): "1",(2, 3): "1",(2, 4): "1",(3, 2): "0",(4, 5): "0",(5, 2): "0",(5, 3): "0",}

            elif n == 8:
                if niveau == "Facile":
                    self.grille_initiale = {(0,1): "1", (0,2): "1", (0,4): "1", (0,6): "1", (0,7): "0", (1,0): "0", (1,4): "0", (3,1): "0",
                                            (3,2): "0", (3,4): "0", (3,6): "0", (3,7): "1", (4,3): "1", 
                                            (4,4): "1", (4,6): "0", (5,0): "1", (6,2): "1", (6,5): "0", (7,1): "0", (7,6): "1",
                                            (7,5): "1" }
                elif niveau == "Moyenne":
                    self.grille_initiale = {(0,4): "1", (1,7): "1", (1,2): "0", (2,0): "0", (2,1): "1", (2,3): "1", (3,7): "1",
                                            (4,0): "1", (4,1): "1", (4,3): "0", (5,2): "0", (5,6): "0", (6,1): "1", (6,6): "0", (7,7): "1" }
                elif niveau == "Difficile":
                    self.grille_initiale = {(0,5): "1", (0,6): "1", (1,3): "0", (1,6): "1", (2,2): "0", (2,3): "0", (5,1): "0",
                                            (5,5): "1", (6,0): "1", (6,7): "1", (7,2): "0", (7,4): "1", (7,6): "0" , (7,7): "0" }
            elif n == 10:
                if niveau == "Facile":
                    self.grille_initiale = {(0,0):"1",(0,1):"0",(0,4):"1", (0,9):"0", (1,1):"0",(1,6):"1",(1,7):"1",(2,0):"1",(3,2):"0",
                                            (3,5):"1",(3,6):"1",(3,8):"0",(4,1):"1",(4,5):"1",(4,6):"1",(5,3):"1",(5,9):"1",(6,1):"0",
                                            (6,2):"0",(6,4):"0",(6,6):"0",(7,0):"1",(7,9):"0",(8,4):"1",(8,8):"1",(9,1):"1",(9,2):"1",
                                            (9,5):"0",(9,7):"0" }
                elif niveau == "Moyenne":
                    self.grille_initiale = {(0,0):"0",(0,4):"1",(0,7):"0",(0,8):"0",(1,2):"0",(1,4):"1",(1,9):"0",(2,0):"0",(2,8):"1",
                                            (3,2):"1",(3,5):"1",(3,6):"0",(4,1):"1",(4,2):"1",(4,6):"0",(4,9):"1",(5,5):"1",(6,6):"0",
                                            (6,9):"0",(7,5):"1",(7,8):"1",(8,3):"1",(8,5):"0",(9,0):"0",(9,7):"1",(9,8):"1" }
                elif niveau == "Difficile":
                    self.grille_initiale = {(0,0):"1",(0,2):"1",(0,2):"1",(0,5):"1",(1,3):"0",(1,7):"1",(2,0):"0",(2,2):"1",(3,1):"1",
                                            (3,5):"1",(3,6):"1",(4,5):"0",(4,7):"0",(5,1):"0",(6,0):"1",(6,3):"1",(6,7):"1",(7,0):"0",
                                            (7,2):"0",(7,4):"0",(8,4):"0"}
            elif n == 12:
                if niveau == "Facile":
                    self.grille_initiale = {(0, 0): "1", (0, 3): "0", (0, 6): "1", (0, 9): "0",(1, 1): "0", (1, 4): "1", (1, 11): "1",(2, 2): "0", (2, 5): "1", (2, 8): "1",
                                            (3, 0): "1", (3, 6): "0", (3, 10): "0",(4, 3): "1", (4, 7): "0", (4, 9): "1",(5, 2): "1", (5, 5): "1", (5, 11): "0",
                                            (6, 1): "0", (6, 4): "1", (6, 8): "0",(7, 0): "1", (7, 7): "1", (7, 10): "0",(8, 3): "0", (8, 6): "1", (8, 9): "0",
                                            (9, 2): "1", (9, 5): "0", (9, 11): "1",(10, 1): "1", (10, 8): "1", (10, 10): "0",(11, 0): "0", (11, 4): "0", (11, 7): "1"}

                elif niveau == "Moyenne":
                    self.grille_initiale = {(0, 0): "0", (0, 3): "1", (0, 6): "0", (0, 9): "1",(1, 2): "1", (1, 5): "0", (1, 8): "0",(2, 1): "1", (2, 4): "0", (2, 7): "1",
                                            (3, 0): "1", (3, 3): "0", (3, 6): "1", (3, 9): "0",(4, 2): "1", (4, 5): "1", (4, 8): "0",
                                            (5, 1): "0", (5, 4): "1", (5, 7): "0",(6, 0): "1", (6, 3): "0", (6, 6): "1", (6, 9): "0",
                                            (7, 2): "0", (7, 5): "1", (7, 8): "1",(8, 1): "0", (8, 4): "1", (8, 7): "0",(9, 0): "1", (9, 3): "0", (9, 6): "1", (9, 9): "0",(10, 2): "1", (10, 5): "0", (10, 8): "1",
                                            (11, 1): "0", (11, 4): "1", (11, 7): "0"}

                elif niveau == "Difficile":
                    self.grille_initiale = {(0, 0): "1", (0, 2): "1", (0, 5): "0", (0, 7): "1", (0, 10): "0",(1, 3): "0", (1, 6): "1", (1, 9): "1",
                                            (2, 1): "0", (2, 4): "1", (2, 8): "1", (2, 11): "0",(3, 0): "1", (3, 7): "1", (3, 10): "0",(4, 2): "0", (4, 5): "1", (4, 9): "1",
                                            (5, 1): "1", (5, 6): "0", (5, 8): "0", (5, 11): "1",(6, 3): "1", (6, 10): "0",(7, 0): "0", (7, 4): "1", (7, 9): "0",
                                            (8, 2): "0", (8, 6): "1", (8, 11): "0",(9, 1): "1", (9, 5): "0", (9, 8): "1", (9, 11): "1",
                                            (10, 3): "0", (10, 7): "1",(11, 0): "1", (11, 4): "0", (11, 6): "1", (11, 9): "0" }

            else:
                self.grille_initiale = {} 

            self.afficher_grille(n)   # afficher la grille generee 

    def afficher_grille(self, n):
        # Detruire les anciens elements de la grille et reinitialiser les cellules
        for widget in self.canvas.winfo_children():
            widget.destroy()
        self.cells = {}
        if self.button_verifier: self.button_verifier.destroy()  # Supprimer le bouton de verification si existant
        if self.button_resoudre: self.button_resoudre.destroy()  # Supprimer le bouton de resolution si existant
        self.button_verifier = tk.Button(self.root, text="Verifier", command=self.verifier_solution) # bouton de verification
        self.button_verifier.pack(pady=5)
        self.button_resoudre=tk.Button(self.root, text="Résoudre", command=self.resoudre_grille) #bouton de resolution
        self.button_resoudre.pack(pady=5)

            # Creer les cases de la grille
        for i in range(n):
            for j in range(n):
                entry = tk.Entry(self.canvas, width=5, justify="center", font=("Arial", 16))
                entry.grid(row=i, column=j)
                
                if (i, j) in self.grille_initiale:    # Si la case est initialisee, on l'affiche
                    val = self.grille_initiale[(i, j)]
                    entry.insert(0, val)
                    entry.config(state="disabled", disabledbackground="#d0e0ff", disabledforeground="black")
                else:    # Sinon, on permet à l'utilisateur de modifier la case 
                    entry.insert(0, "")     
                    entry.config(state="disabled")
                    entry.bind("<Button-1>", lambda e, x=i, y=j: self.modifier_cell(x, y))
                    
                self.cells[(i, j)] = entry

    def modifier_cell(self, i, j):   # Modifier le contenu de la cellule lorsque l'utilisateur clique dessus
        cell = self.cells[(i, j)]
        val = cell.get()
        new_val = {"": "0", "0": "1", "1": ""}[val] # alterner la valeur entre "", "0", et "1"
        cell.config(state="normal")
        cell.delete(0, tk.END)
        cell.insert(0, new_val)
        cell.config(state="disabled")

    def solution_dict(self): # Recuperer la solution de la grille sous forme de dictionnaire
        n = self.taille_grille.get()
        solution = {}
        for i in range(n):
            for j in range(n):
                val = self.cells[(i, j)].get()
                if val == "":
                    return None  # solution incomplete
                indice = i * n + j + 1
                solution[indice] = val == "1"  # Ajouter la valeur de la cellule au dictionnaire
        return solution

    def verifier_solution(self):  # Verifier la solution en comparant avec les regles
        solution = self.solution_dict()
        if not solution:
            messagebox.showerror("Erreur", "Complete toute la grille (pas de cases vides)")
            return

        fichiers = ["regle1.dimacs", "regle2.dimacs", "regle3.dimacs"]
        resultats = []

        for idx, fichier in enumerate(fichiers, 1):  # Verifier chaque regle
            try:
                #clauses, num_vars = parse_dimacs(fichier)
                s = Solver()
                z3_vars,num_vars=ajouter_dimacs(fichier, solution, s)
                """
                #vars_z3 = {i: Bool(f'v_{i}') for i in range(1, num_vars + 1)}

                for clause in clauses:
                    litteraux = [vars_z3[abs(l)] if l > 0 else Not(vars_z3[abs(l)]) for l in clause]
                    s.add(Or(litteraux))

                for i in range(1, num_vars + 1):
                    s.add(vars_z3[i] == solution[i])
                """
                ajouter_var(s, solution, num_vars, z3_vars)  # Ajouter les variables à la solution
                if s.check() == sat:
                    resultats.append(f"Contrainte {idx} satisfaite")
                else:
                    resultats.append(f"Contrainte {idx} violee ×")

            except Exception as e:
                resultats.append(f"Erreur lecture {fichier}: {e}")

        messagebox.showinfo("Resultat", "\n".join(resultats))  # Afficher les resultats dans une fenetre


if __name__ == "__main__":
    root = tk.Tk()   # Creer la fenetre principale
    app = TakuzuInterface(root)  # Creer l'interface Takuzu
    root.mainloop()  # Lancer la boucle principale de l'interface 
