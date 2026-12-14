def niveau_stock(quantite: int) -> str:
    # Reprise de la partie 3.2
    if quantite == 0:
        return "RUPTURE"
    if quantite < 10:
        return "FAIBLE"
    return "OK"


# ===== 5.1 Un produit =====
produit = {"nom": "Eclair", "prix": 2.80, "stock": 8, "categorie": "patisserie"}

print(f"{produit['nom']} : {produit['prix']:.2f} €")

produit["prix"] = produit["prix"] * 1.05  # + 5 %
produit["bio"] = True                     # une clé qui n'existe pas encore est créée
del produit["categorie"]                  # supprime la clé et sa valeur

for cle, valeur in produit.items():
    print(f"{cle} = {valeur}")

# ===== 5.2 Le catalogue =====
catalogue = [
    {"nom": "Baguette", "prix": 1.20, "stock": 40, "categorie": "pain"},
    {"nom": "Pain complet", "prix": 2.10, "stock": 0, "categorie": "pain"},
    {"nom": "Croissant", "prix": 1.10, "stock": 25, "categorie": "viennoiserie"},
    {"nom": "Pain au chocolat", "prix": 1.30, "stock": 20, "categorie": "viennoiserie"},
    {"nom": "Eclair", "prix": 2.80, "stock": 8, "categorie": "patisserie"},
    {"nom": "Tarte aux pommes", "prix": 3.50, "stock": 5, "categorie": "patisserie"},
]

# 1. Affichage : chaque élément de la liste est un dictionnaire
for p in catalogue:
    print(f"{p['nom']} | {p['prix']:.2f} € | stock : {p['stock']} ({niveau_stock(p['stock'])})")

# 2. Valeur du stock
valeur_stock = 0
for p in catalogue:
    valeur_stock += p["prix"] * p["stock"]
print(f"Valeur du stock : {valeur_stock:.2f} €")


# 3. Recherche
def rechercher_produit(catalogue: list, nom: str):
    for p in catalogue:
        # .lower() pour comparer sans tenir compte des majuscules
        if p["nom"].lower() == nom.lower():
            return p
    return None  # on a tout parcouru sans trouver


print(rechercher_produit(catalogue, "croissant"))
print(rechercher_produit(catalogue, "brioche"))  # None

# ===== 5.3 Compter par catégorie =====
compteur = {}

for p in catalogue:
    categorie = p["categorie"]
    if categorie in compteur:      # la clé existe déjà : on ajoute 1
        compteur[categorie] += 1
    else:                          # première fois : on crée la clé
        compteur[categorie] = 1

print(compteur)  # {'pain': 2, 'viennoiserie': 2, 'patisserie': 2}
