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