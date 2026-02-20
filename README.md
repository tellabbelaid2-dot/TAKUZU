## Les Préréquis

-SAT SOLVER:
    -Z3 (aussi appelé Z3 Theorem Prover) créer par Microsoft Research (https://github.com/Z3Prover/z3)
        -INSTALLATION
            Installation (d'apres le lien Github) pour python:

            pip install z3-solver

            a noter!!!
                on our linux system, with the latest pip release it isnt simply possible to run this command, 
                as it returns the following error:

                error: externally-managed-environment
                
                to get around this issue, we created a python virual environment as follows:

                1. create the virtual environment named "myenv"
                
                python3 -m venv myenv   
                    
                    (pour apprendre plus: https://docs.python.org/3/library/venv.html)

                2. launch the given virtual environment

                source myenv/bin/activate 

                3. install the required packages

                pip install z3-solver      

                
                to run the virtual environment (which now has the required packages), run before every use:

                -source myenv/bin/activate  

                another possible solution is running the installation command with the flag `--break-system-packages`
                which is however not recommended

            Sur Windows : 
                1- installer python https://www.python.org/downloads/windows/
                  Avant de cliquer sur le bouton "Install Now", il faut cocher la case "Add Python to PATH".

                2- Créer un environment virtuel 
                    cd chemin\vers\le\projet
                    python -m venv myenv
                    myenv\Scripts\activate 

                3- Installer z3-solver 
                    pip install z3-solver

                4- Executer le programme 
                    python [nom de fichier] (ex: python jouer_takuzu.py)



-Iterools (https://docs.python.org/3/library/itertools.html)
    -la fonction "combinations" pour la combinaison (sans répétition) 
    et la fonction "product" pour la produit cartésien, utiliser dans "generer_regles.py"

-Tkinter (https://docs.python.org/3/library/tkinter.html)
    -pour la création d'une interface graphique dans "jouer_takuzu.py"
