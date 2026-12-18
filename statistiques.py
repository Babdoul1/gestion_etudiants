from etudiants import etudiants
from notes import calculer_moyenne


def statistiques_classe():
    print("\n--- STATISTIQUES DE LA CLASSE ---")

    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
        return

    total = len(etudiants)
    moyennes = []
    admis = 0
    ajournes = 0

    for etudiant in etudiants:
        moyenne = calculer_moyenne(etudiant["notes"])

        if moyenne is not None:
            moyennes.append(moyenne)

            if moyenne >= 10:
                admis += 1
            else:
                ajournes += 1

    print("Nombre total d'étudiants :", total)
    print("Nombre d'étudiants avec notes complètes :", len(moyennes))

    if len(moyennes) > 0:
        moyenne_classe = sum(moyennes) / len(moyennes)
        print("Moyenne générale de la classe :", round(moyenne_classe, 2))
        print("Nombre d'admis :", admis)
        print("Nombre d'ajournés :", ajournes)
    else:
        print("Aucune note complète pour calculer les statistiques.")