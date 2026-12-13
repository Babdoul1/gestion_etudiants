# Liste des filières
filieres = ("GELO", "SRT", "DevWeb")

# Liste des étudiants
etudiants = []


# PARTIE 3 : AJOUTER UN ETUDIANT
def ajouter_etudiant():
    print("\n--- AJOUTER UN ETUDIANT ---")

    matricule = input("Matricule : ")

    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("Ce matricule existe déjà.")
            return

    nom = input("Nom : ")
    prenom = input("Prenom : ")

    try:
        age = int(input("Age : "))
    except ValueError:
        print("L'âge doit être un nombre.")
        return

    if age < 16:
        print("Age minimum : 16 ans.")
        return

    print("Filieres disponibles :", filieres)
    filiere = input("Filiere : ")

    if filiere not in filieres:
        print("Filiere invalide.")
        return

    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere,
        "notes": {}
    }

    etudiants.append(etudiant)

    print("Etudiant ajouté avec succès !")


# PARTIE 3 : AFFICHER LES ETUDIANTS
def afficher_etudiants():
    print("\n--- LISTE DES ETUDIANTS ---")

    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
    else:
        for etudiant in etudiants:
            print("----------------------")
            print("Matricule :", etudiant["matricule"])
            print("Nom :", etudiant["nom"])
            print("Prenom :", etudiant["prenom"])
            print("Age :", etudiant["age"])
            print("Filiere :", etudiant["filiere"])

        print("Nombre total :", len(etudiants))


# PARTIE 4 : RECHERCHER UN ETUDIANT
def rechercher_etudiant():
    print("\n--- RECHERCHER UN ETUDIANT ---")

    matricule = input("Entrer le matricule : ")

    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("Etudiant trouvé !")
            print("Nom :", etudiant["nom"])
            print("Prenom :", etudiant["prenom"])
            print("Age :", etudiant["age"])
            print("Filiere :", etudiant["filiere"])
            return etudiant

    print("Etudiant introuvable.")
    return None