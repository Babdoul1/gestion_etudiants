# PARTIE 1 : SAISIE DES INFORMATIONS D'UN ÉTUDIANT
# PARTIE 2 : MENU INTERACTIF
# PARTIE 3 : DICTIONNAIRE POUR STOCKER L'ÉTUDIANT
# PARTIE 4 : TUPLE DES FILIÈRES
# PARTIE 5 : LISTE DES ÉTUDIANTS (questions 10 et 11)

# Liste qui contient tous les étudiants enregistrés
etudiants = []

# Les filières proposées par l'école (tuple : on ne peut plus le modifier)
FILIERES = ("GELO", "SRT", "DevWeb")


def afficher_filieres():
    """Affiche les filières disponibles et leur nombre."""
    print(f"\nFilières disponibles ({len(FILIERES)}) :", ", ".join(FILIERES))


def trouver_etudiant(matricule):
    """Retourne l'étudiant qui possède ce matricule, ou None s'il n'existe pas."""
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            return etudiant
    return None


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
    if trouver_etudiant(etudiant["matricule"]) is not None:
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


def rechercher_etudiant():
    """Recherche un étudiant à partir de son matricule."""
    print("\n--- RECHERCHE D'UN ÉTUDIANT ---")

    if not etudiants:
        print("Aucun étudiant enregistré.")
        return

    matricule = input("Entrer le matricule : ").strip()
    etudiant = trouver_etudiant(matricule)

    if etudiant is None:
        print("Aucun étudiant ne possède ce matricule.")
    else:
        afficher_un_etudiant(etudiant)
        # Vérifie que l'étudiant appartient bien à la liste
        if etudiant in etudiants:
            print("L'étudiant est présent dans la liste.")


def afficher_etudiant_par_indice():
    """Affiche les informations d'un étudiant à partir de son indice dans la liste."""
    print("\n--- AFFICHER UN ÉTUDIANT PAR SON INDICE ---")

    if not etudiants:
        print("Aucun étudiant enregistré.")
        return

    afficher_etudiants()

    try:
        indice = int(input("\nIndice de l'étudiant : "))
    except ValueError:
        print("Erreur : l'indice doit être un nombre entier.")
        return

    if indice < 0 or indice >= len(etudiants):
        print("Erreur : indice invalide.")
        return

    print(f"\n--- Étudiant n°{indice} ---")
    afficher_un_etudiant(etudiants[indice])


def trier_etudiants():
    """Trie la liste des étudiants selon un critère choisi."""
    print("\n--- TRIER LES ÉTUDIANTS ---")

    if len(etudiants) < 2:
        print("Il faut au moins deux étudiants pour effectuer un tri.")
        return

    print("Critères possibles : nom, prenom, age, filiere")
    critere = input("Trier par : ").strip().lower()

    if critere == "nom":
        etudiants.sort(key=lambda etudiant: etudiant["nom"].lower())
    elif critere == "prenom":
        etudiants.sort(key=lambda etudiant: etudiant["prenom"].lower())
    elif critere == "age":
        etudiants.sort(key=lambda etudiant: etudiant["age"])
    elif critere == "filiere":
        etudiants.sort(key=lambda etudiant: etudiant["filiere"])
    else:
        print("Critère invalide.")
        return

    print(f"\nListe triée par {critere} :")
    afficher_etudiants()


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
    print("7. Afficher un étudiant par indice")
    print("8. Trier les étudiants")
    print("9. Quitter")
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
            rechercher_etudiant()

        elif choix == "4":
            print("Enregistrer les notes (à venir)")

        elif choix == "5":
            print("Afficher le bulletin (à venir)")

        elif choix == "6":
            print("Afficher les statistiques (à venir)")

        elif choix == "7":
            afficher_etudiant_par_indice()

        elif choix == "8":
            trier_etudiants()

        elif choix == "9":
            print("Au revoir !")
            return

        else:
            print("Choix invalide. Réessayez.")


if __name__ == "__main__":
    lancer_menu()
