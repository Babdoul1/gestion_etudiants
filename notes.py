# Partie 6 et 7 : gestion des notes et bulletins
from etudiants import rechercher_etudiant

# Calcul de la moyenne de trois matières
moyenne = lambda python, mathematiques, anglais: (
    python + mathematiques + anglais
) / 3

# Partie 6 : enregistrement des notes
def saisir_notes():
    print("\n--- ENREGISTRER LES NOTES ---")

    etudiant = rechercher_etudiant()

    if etudiant is None:
        return

    notes = {}

    matieres = ["Python", "Mathematiques", "Anglais"]

    for matiere in matieres:
        while True:
            try:
                note = float(input("Note en " + matiere + " : "))

                if 0 <= note <= 20:
                    notes[matiere] = note
                    break
                else:
                    print("La note doit être entre 0 et 20.")

            except ValueError:
                print("Erreur : entrez un nombre.")

    etudiant["notes"] = notes

    print("Notes enregistrées avec succès !")


def calculer_moyenne(notes):
    if len(notes) != 3:
        return None

    return moyenne(
        notes["Python"],
        notes["Mathematiques"],
        notes["Anglais"]
    )

# Partie 7 : génération du bulletin de notes
def generer_bulletin():
    print("\n--- BULLETIN DE NOTES ---")

    etudiant = rechercher_etudiant()

    if etudiant is None:
        return

    notes = etudiant["notes"]

    if len(notes) != 3:
        print("Les notes de cet étudiant ne sont pas encore complètes.")
        return

    resultat = calculer_moyenne(notes)

    print("\nNom :", etudiant["nom"], etudiant["prenom"])
    print("Matricule :", etudiant["matricule"])
    print("Filiere :", etudiant["filiere"])

    print("\n--- NOTES ---")
    print("Python :", notes["Python"])
    print("Mathematiques :", notes["Mathematiques"])
    print("Anglais :", notes["Anglais"])

    print("\nMoyenne :", round(resultat, 2))

    if resultat >= 10:
        print("Décision : ADMIS")
    else:
        print("Décision : AJOURNE")
 