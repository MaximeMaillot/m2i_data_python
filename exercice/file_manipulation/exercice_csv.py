import csv

FICHIER = "employes.csv"
COLONNES = ["id", "nom", "service", "salaire", "ville"]


def get_relative_path(chemin):
    return r"./exercice/file_manipulation/" + chemin


def lire_employes(chemin):
    """1. Retourner une liste de dictionnaires, avec id et salaire en int."""
    with open(get_relative_path(chemin), "r", encoding="UTF-8") as file:
        employes = list(csv.DictReader(file, delimiter=","))
    return employes


def filtrer_par_ville(employes, ville):
    """2. Retourner les employés de la ville donnée."""
    filtered_employes = []
    for employe in employes:
        if employe["ville"] == ville:
            filtered_employes.append(ville)
    return filtered_employes


def salaire_moyen_par_service(employes):
    """3. Retourner un dict {service: salaire moyen}."""
    services = {}
    for employe in employes:
        if employe["service"] in services:
            services[employe["service"]]["count"] += 1
            services[employe["service"]]["total"] += float(employe["salaire"])
        else:
            services[employe["service"]] = {
                "count": 1,
                "total": float(employe["salaire"]),
            }
    result = {}
    for service, service_data in services.items():
        result[service] = service_data["total"] / service_data["count"]
    return result


def ajouter_employe(chemin, employe):
    """4. Ajouter une ligne à la fin du fichier (mode "a", sans en-tête)."""
    with open(get_relative_path(chemin), "a", newline="", encoding="UTF-8") as file:
        writer = csv.DictWriter(file, delimiter=",", fieldnames=employe.keys())
        writer.writerow(employe)


def augmenter(employes, service, pourcentage):
    """5. Augmenter les salaires d'un service (salaires arrondis en int)."""
    for employe in employes:
        if employe["service"] == service:
            employe["salaire"] = round(
                float(employe["salaire"]) * (1 + pourcentage / 100)
            )


def ecrire_employes(chemin, employes):
    """6. Écrire l'en-tête puis tous les employés."""
    with open(get_relative_path(chemin), "w", newline="", encoding="UTF-8") as file:
        writer = csv.DictWriter(file, fieldnames=employes[0].keys(), delimiter=",")
        writer.writeheader()
        for employe in employes:
            writer.writerow(employe)


def supprimer_employe(employes: list[dict], employe_id):
    """7. Retourner une nouvelle liste sans cet employé."""
    index = -1
    for idx, employe in enumerate(employes):
        if int(employe["id"]) == int(employe_id):
            index = idx
            break
    if index >= 0:
        employes.pop(index)
    return employes


def exporter_pour_excel(chemin, employes: list):
    """8. Écrire les employés triés par salaire décroissant, séparateur ";"."""
    sorted_employes = sorted(
        employes, key=lambda employe: int(employe["salaire"]), reverse=True
    )
    with open(get_relative_path(chemin), "w", newline="", encoding="UTF-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=sorted_employes[0].keys(), delimiter=";"
        )
        writer.writeheader()
        for employe in sorted_employes:
            writer.writerow(employe)


def main():
    employes = lire_employes(FICHIER)
    print("Nombre :", len(employes))  # attendu : 8
    print("À Lille :", len(filtrer_par_ville(employes, "Lille")))  # attendu : 4
    print("Moyennes :", salaire_moyen_par_service(employes))  # IT : 43500.0

    nouveau = {
        "id": 9,
        "nom": "Inès Robert",
        "service": "RH",
        "salaire": 36000,
        "ville": "Lyon",
    }
    ajouter_employe(FICHIER, nouveau)  # relancer le script ajoutera un doublon

    employes = lire_employes(FICHIER)
    augmenter(employes, "IT", 10)
    employes = supprimer_employe(employes, 2)
    ecrire_employes("employes_maj.csv", employes)
    exporter_pour_excel("employes_excel.csv", employes)
    print("Terminé : vérifie les deux fichiers créés.")


if __name__ == "__main__":
    main()
