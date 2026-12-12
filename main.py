# PARTIE 1 : SAISIE DES INFORMATIONS D'UN ETUDIANT

# Liste pour conserver les matricules déjà utilisés
matricules = []

# Saisie des informations
matricule = input("Entrer le matricule : ")
nom = input("Entrer le nom : ")
prenom = input("Entrer le prenom : ")
age = int(input("Entrer l'age : "))
filiere = input("Entrer la filiere : ")

# Vérification des informations
if age >= 16 and matricule not in matricules:

    # Enregistrement des informations
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }

    matricules.append(matricule)

    print("\nEtudiant enregistre avec succes !")

    # Affichage du résumé
    print("\n--- INFORMATIONS DE L'ETUDIANT ---")
    print("Matricule :", etudiant["matricule"])
    print("Nom :", etudiant["nom"])
    print("Prenom :", etudiant["prenom"])
    print("Age :", etudiant["age"])
    print("Filiere :", etudiant["filiere"])

else:
    print("Erreur : age insuffisant ou matricule deja utilise.")
    
    # PARTIE 2 : MENU INTERACTIF

while True:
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

    choix = input("Votre choix : ")

    if choix == "1":
        print("Ajouter un étudiant")

    elif choix == "2":
        print("Afficher les étudiants")

    elif choix == "3":
        print("Rechercher un étudiant")

    elif choix == "4":
        print("Enregistrer les notes")

    elif choix == "5":
        print("Afficher le bulletin")

    elif choix == "6":
        print("Afficher les statistiques")

    elif choix == "7":
        print("Au revoir !")
        break

    else:
        print("Choix invalide. Réessayez.")