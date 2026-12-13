# PARTIE 1 : SAISIE DES INFORMATIONS D'UN ÉTUDIANT
# PARTIE 2 : MENU INTERACTIF
# PARTIE 3 : DICTIONNAIRE POUR STOCKER L'ÉTUDIANT
# PARTIE 4 : TUPLE DES FILIÈRES
# PARTIE 5 : LISTE DES ÉTUDIANTS

# Liste qui contient tous les étudiants enregistrés
etudiants = []

# Les filières proposées par l'école (tuple : on ne peut plus le modifier)
FILIERES = ("GELO", "SRT", "DevWeb")


def afficher_filieres():
    """Affiche les filières disponibles et leur nombre."""
    print(f"\nFilières disponibles ({len(FILIERES)}) :", ", ".join(FILIERES))


def saisir_etudiant():
    """Demande les informations de l'étudiant et les retourne dans un dictionnaire."""
    print("\n--- AJOUT D'UN ÉTUDIANT ---")
    afficher_filieres()

    # Saisie des informations
    matricule = input("Matricule : ").strip()
    nom = input("Nom : ").strip()
    prenom = input("Prénom : ").strip()

    try:
        age = int(input("Âge : "))
    except ValueError:
        print("Erreur : l'âge doit être un nombre entier.")
        return None

    filiere = input("Filière : ").strip()

    # Vérification des informations
    if age < 16:
        print("Erreur : l'étudiant doit avoir au moins 16 ans.")
        return None

    if filiere not in FILIERES:
        print(f"Erreur : la filière '{filiere}' n'existe pas.")
        afficher_filieres()
        return None

    # Enregistrement des informations dans un dictionnaire
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere,
    }
    return etudiant


def afficher_un_etudiant(etudiant):
    """Affiche le résumé des informations d'un étudiant."""
    print("\n--- INFORMATIONS DE L'ÉTUDIANT ---")
    print("Matricule :", etudiant["matricule"])
    print("Nom       :", etudiant["nom"])
    print("Prénom    :", etudiant["prenom"])
    print("Âge       :", etudiant["age"], "ans")
    print("Filière   :", etudiant["filiere"])


def ajouter_etudiant():
    """Saisit un étudiant, vérifie le matricule puis l'ajoute à la liste."""
    etudiant = saisir_etudiant()

    if etudiant is None:
        return

    # Vérifie que le matricule n'existe pas déjà
    for existant in etudiants:
        if existant["matricule"] == etudiant["matricule"]:
            print("Erreur : ce matricule existe déjà.")
            return

    etudiants.append(etudiant)
    print("\nÉtudiant enregistré avec succès !")
    afficher_un_etudiant(etudiant)


def afficher_etudiants():
    """Affiche la liste complète des étudiants et le nombre total."""
    print("\n--- LISTE DES ÉTUDIANTS ---")

    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
        return

    for indice, etudiant in enumerate(etudiants):
        print(f"\n--- Étudiant n°{indice} ---")
        afficher_un_etudiant(etudiant)

    print("\nNombre total d'étudiants :", len(etudiants))


def afficher_menu():
    """Affiche le menu interactif provisoire."""
    print("\n================================")
    print("       GESTION DES ETUDIANTS")
    print("================================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("================================")


def lancer_menu():
    """Affiche le menu et exécute le choix de l'utilisateur."""
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_etudiant()

        elif choix == "2":
            afficher_etudiants()

        elif choix == "3":
            print("Rechercher un étudiant (à venir)")

        elif choix == "4":
            print("Enregistrer les notes (à venir)")

        elif choix == "5":
            print("Afficher le bulletin (à venir)")

        elif choix == "6":
            print("Afficher les statistiques (à venir)")

        elif choix == "7":
            print("Au revoir !")
            return

        else:
            print("Choix invalide. Réessayez.")


if __name__ == "__main__":
    lancer_menu()
