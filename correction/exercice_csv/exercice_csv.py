import csv

FICHIER = "employes.csv"
COLONNES = ["id", "nom", "service", "salaire", "ville"]


def lire_employes(chemin):
    """1. Retourner une liste de dictionnaires, avec id et salaire en int."""



def filtrer_par_ville(employes, ville):
    """2. Retourner les employés de la ville donnée."""



def salaire_moyen_par_service(employes):
    """3. Retourner un dict {service: salaire moyen}."""



def ajouter_employe(chemin, employe):
    """4. Ajouter une ligne à la fin du fichier (mode "a", sans en-tête)."""



def augmenter(employes, service, pourcentage):
    """5. Augmenter les salaires d'un service (salaires arrondis en int)."""


def ecrire_employes(chemin, employes):
    """6. Écrire l'en-tête puis tous les employés."""



def supprimer_employe(employes, employe_id):
    """7. Retourner une nouvelle liste sans cet employé."""



def exporter_pour_excel(chemin, employes):
    """8. Écrire les employés triés par salaire décroissant, séparateur ";"."""
  


def main():
    employes = lire_employes(FICHIER)
    print("Nombre :", len(employes))                      # attendu : 8
    print("À Lille :", len(filtrer_par_ville(employes, "Lille")))  # attendu : 4
    print("Moyennes :", salaire_moyen_par_service(employes))       # IT : 43500.0

    nouveau = {"id": 9, "nom": "Inès Robert", "service": "RH",
               "salaire": 36000, "ville": "Lyon"}
    ajouter_employe(FICHIER, nouveau)  # relancer le script ajoutera un doublon

    employes = lire_employes(FICHIER)
    augmenter(employes, "IT", 10)
    employes = supprimer_employe(employes, 2)
    ecrire_employes("employes_maj.csv", employes)
    exporter_pour_excel("employes_excel.csv", employes)
    print("Terminé : vérifie les deux fichiers créés.")


if __name__ == "__main__":
    main()
