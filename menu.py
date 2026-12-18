# Importation des fonctions du fichier etudiants.py
from etudiants import (
    ajouter_etudiant,
    afficher_etudiants,
    rechercher_etudiant
)

# Importation des fonctions du fichier notes.py
from notes import (
    saisir_notes,
    generer_bulletin
)
# Importation des statistiques
from statistiques import statistiques_classe

def afficher_menu():

    while True:
        print("\n================================")
        print("       GESTION DES ETUDIANTS")
        print("================================")
        print("1. Ajouter un étudiant")
        print("2. Afficher les étudiants")
        print("3. Rechercher un étudiant")
        print("4. Enregistrer les notes")
        print("5. Afficher le bulletin")
        print("6. Statistiques")
        print("7. Quitter")
        print("================================")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_etudiant()

        elif choix == "2":
            afficher_etudiants()

        elif choix == "3":
            rechercher_etudiant()

        elif choix == "4":
            saisir_notes()

        elif choix == "5":
            generer_bulletin()

        elif choix == "6":
            statistiques_classe()

        elif choix == "7":
            print("Merci d'avoir utilisé notre application !")
            break

        else:
            print("Choix invalide. Veuillez réessayer.")