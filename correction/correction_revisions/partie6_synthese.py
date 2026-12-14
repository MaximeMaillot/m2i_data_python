# ===== Fonctions reprises des parties précédentes =====

def calculer_prix(prix_unitaire: float, quantite: int, remise: float = 0) -> float:
    total = prix_unitaire * quantite
    return total * (1 - remise / 100)


def niveau_stock(quantite: int) -> str:
    if quantite == 0:
        return "RUPTURE"
    if quantite < 10:
        return "FAIBLE"
    return "OK"


def rechercher_produit(catalogue: list, nom: str):
    for p in catalogue:
        if p["nom"].lower() == nom.lower():
            return p
    return None


# ===== Options du menu =====

def afficher_catalogue(catalogue: list):
    for p in catalogue:
        print(f"{p['nom']} | {p['prix']:.2f} € | stock : {p['stock']} ({niveau_stock(p['stock'])})")


def ajouter_au_panier(catalogue: list, panier: dict):
    nom = input("Produit : ")
    produit = rechercher_produit(catalogue, nom)

    if produit is None:
        print("Produit inconnu")
        return  # on arrête la fonction ici

    quantite = int(input("Quantité : "))

    if quantite > produit["stock"]:
        print(f"Stock insuffisant, il reste {produit['stock']}")
        return

    # On utilise le vrai nom du produit comme clé (avec ses majuscules)
    cle = produit["nom"]
    if cle in panier:
        panier[cle] += quantite
    else:
        panier[cle] = quantite

    produit["stock"] -= quantite  # le dictionnaire du catalogue est modifié directement
    print(f"{quantite} x {cle} ajouté(s) au panier")


def total_panier(catalogue: list, panier: dict) -> float:
    total = 0
    for nom, quantite in panier.items():
        produit = rechercher_produit(catalogue, nom)
        total += calculer_prix(produit["prix"], quantite)
    return total


def afficher_panier(catalogue: list, panier: dict):
    # Un dictionnaire vide vaut False dans un if
    if not panier:
        print("Panier vide")
        return

    for nom, quantite in panier.items():
        produit = rechercher_produit(catalogue, nom)
        sous_total = calculer_prix(produit["prix"], quantite)
        print(f"{quantite} x {nom} : {sous_total:.2f} €")

    print(f"Total : {total_panier(catalogue, panier):.2f} €")


def valider_commande(catalogue: list, panier: dict, ventes: dict) -> float:
    # Retourne le montant encaissé, pour que main() mette à jour le chiffre d'affaires
    if not panier:
        print("Panier vide")
        return 0

    total = total_panier(catalogue, panier)

    # Bonus : un client Or (100 points ou plus) a 10 % au lieu de 5 %
    points = int(input("Points de fidélité du client (0 si aucun) : "))
    remise = 0
    if total >= 20 and points >= 100:
        remise = 10
    elif total >= 20:
        remise = 5

    a_payer = total * (1 - remise / 100)

    print("===== TICKET =====")
    afficher_panier(catalogue, panier)
    print(f"Remise : {remise} %")
    print(f"À payer : {a_payer:.2f} €")
    print("==================")

    # Bonus : on mémorise les quantités vendues par produit
    for nom, quantite in panier.items():
        if nom in ventes:
            ventes[nom] += quantite
        else:
            ventes[nom] = quantite

    panier.clear()  # vide le dictionnaire pour le client suivant
    return a_payer


def reapprovisionner(catalogue: list):
    nom = input("Produit à réapprovisionner : ")
    produit = rechercher_produit(catalogue, nom)

    if produit is None:
        print("Produit inconnu")
        return

    quantite = int(input("Quantité à ajouter : "))
    produit["stock"] += quantite
    print(f"Nouveau stock de {produit['nom']} : {produit['stock']}")


def alertes_stock(catalogue: list):
    nb_alertes = 0
    for p in catalogue:
        niveau = niveau_stock(p["stock"])
        if niveau != "OK":
            print(f"{p['nom']} : {niveau} ({p['stock']})")
            nb_alertes += 1

    if nb_alertes == 0:
        print("Aucune alerte")


# ===== Bonus =====

def retirer_du_panier(catalogue: list, panier: dict):
    nom = input("Produit à retirer : ")
    produit = rechercher_produit(catalogue, nom)

    if produit is None or produit["nom"] not in panier:
        print("Ce produit n'est pas dans le panier")
        return

    # pop retire la clé du panier et renvoie sa quantité
    quantite = panier.pop(produit["nom"])
    produit["stock"] += quantite  # la marchandise retourne en rayon
    print(f"{quantite} x {produit['nom']} retiré(s) du panier")


def meilleure_vente(ventes: dict):
    if not ventes:
        print("Aucune vente pour le moment")
        return

    meilleur_nom = ""
    meilleure_quantite = 0
    for nom, quantite in ventes.items():
        if quantite > meilleure_quantite:
            meilleur_nom = nom
            meilleure_quantite = quantite

    print(f"Meilleure vente : {meilleur_nom} ({meilleure_quantite} vendu(s))")


# ===== Programme principal =====

def main():
    catalogue = [
        {"nom": "Baguette", "prix": 1.20, "stock": 40, "categorie": "pain"},
        {"nom": "Pain complet", "prix": 2.10, "stock": 0, "categorie": "pain"},
        {"nom": "Croissant", "prix": 1.10, "stock": 25, "categorie": "viennoiserie"},
        {"nom": "Pain au chocolat", "prix": 1.30, "stock": 20, "categorie": "viennoiserie"},
        {"nom": "Eclair", "prix": 2.80, "stock": 8, "categorie": "patisserie"},
        {"nom": "Tarte aux pommes", "prix": 3.50, "stock": 5, "categorie": "patisserie"},
    ]
    panier = {}            # {nom_du_produit: quantite}
    ventes = {}            # bonus : {nom_du_produit: quantite_vendue}
    chiffre_affaires = 0

    while True:
        print("""
=== LE BON PAIN ===
1. Afficher le catalogue
2. Ajouter un produit au panier
3. Afficher le panier
4. Valider la commande
5. Réapprovisionner un produit
6. Alertes de stock
7. Retirer un produit du panier (bonus)
8. Meilleure vente (bonus)
0. Quitter""")
        choix = input("Votre choix : ")

        match choix:
            case "1":
                afficher_catalogue(catalogue)
            case "2":
                ajouter_au_panier(catalogue, panier)
            case "3":
                afficher_panier(catalogue, panier)
            case "4":
                chiffre_affaires += valider_commande(catalogue, panier, ventes)
            case "5":
                reapprovisionner(catalogue)
            case "6":
                alertes_stock(catalogue)
            case "7":
                retirer_du_panier(catalogue, panier)
            case "8":
                meilleure_vente(ventes)
            case "0":
                print(f"Chiffre d'affaires du jour : {chiffre_affaires:.2f} €")
                print("Au revoir !")
                break
            case _:
                print("Choix invalide")


main()
