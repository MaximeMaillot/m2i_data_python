import csv

FICHIER = "./Exercices/exercice_csv/"
COLONNES = ["id", "nom", "service", "salaire", "ville"]


def lire_employes(chemin):
    """1. Retourner une liste de dictionnaires, avec id et salaire en int."""
    with open(chemin, newline="", encoding="utf-8") as f:
        employes = list(csv.DictReader(f))
    for e in employes:
        e["id"] = int(e["id"])
        e["salaire"] = int(e["salaire"])
    return employes


def filtrer_par_ville(employes, ville):
    """2. Retourner les employés de la ville donnée."""
    # ma_liste = []
    # for e in employes:
    #     if e["ville"] == ville:
    #         ma_liste.append(e)

    # return ma_liste
    # Liste comprehension
    return [e for e in employes if e["ville"] == ville]


def salaire_moyen_par_service(employes):
    """3. Retourner un dict {service: salaire moyen}."""
    salaires = {}
    for e in employes:
        salaires.setdefault(e["service"], []).append(e["salaire"])
    print(salaires)
    return {service: sum(v) / len(v) for service, v in salaires.items()}


def ajouter_employe(chemin, employe):
    """4. Ajouter une ligne à la fin du fichier (mode "a", sans en-tête)."""
    with open(chemin, "a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=COLONNES).writerow(employe)


def augmenter(employes, service, pourcentage):
    """5. Augmenter les salaires d'un service (salaires arrondis en int)."""
    for e in employes:
        if e["service"] == service:
            e["salaire"] = round(e["salaire"] * (1 + pourcentage / 100))


def ecrire_employes(chemin, employes):
    """6. Écrire l'en-tête puis tous les employés."""
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLONNES)
        writer.writeheader()
        writer.writerows(employes)


def supprimer_employe(employes, employe_id):
    """7. Retourner une nouvelle liste sans cet employé."""
    return [e for e in employes if e["id"] != employe_id]


def exporter_pour_excel(chemin, employes):
    """8. Écrire les employés triés par salaire décroissant, séparateur ";"."""
    tries = sorted(employes, key=lambda employe: employe["salaire"], reverse=True)
    # utf-8-sig : permet à Excel d'afficher correctement les accents
    with open(chemin, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=COLONNES, delimiter=";")
        writer.writeheader()
        writer.writerows(tries)


def main():
    employes = lire_employes(FICHIER + "employes.csv")
    print("Nombre :", len(employes))                      # attendu : 8
    print("À Lille :", len(filtrer_par_ville(employes, "Lille")))  # attendu : 4
    print("Moyennes :", salaire_moyen_par_service(employes))       # IT : 43500.0

    nouveau = {"id": 9, "nom": "Inès Robert", "service": "RH",
               "salaire": 36000, "ville": "Lyon"}
    ajouter_employe(FICHIER + "employes.csv", nouveau)  # relancer le script ajoutera un doublon

    employes = lire_employes(FICHIER + "employes.csv")
    augmenter(employes, "IT", 10)
    employes = supprimer_employe(employes, 2)
    ecrire_employes(FICHIER + "employes_maj.csv", employes)
    exporter_pour_excel(FICHIER + "employes_excel.csv", employes)
    print("Terminé : vérifie les deux fichiers créés.")


if __name__ == "__main__":
    main()
