# Programme de recette du TP « La boutique de Léa ».
# NE PAS MODIFIER CE FICHIER : vos classes doivent le faire fonctionner tel quel,
# et sa sortie doit être identique, caractère pour caractère, à celle de l'énoncé.

from produit import Produit
from catalogue import Catalogue
from panier import Panier

# Le catalogue de la boutique, tel qu'il est exporté par l'ancien logiciel :
# une ligne par produit, au format  nom;prix;stock
LIGNES = [
    "Clavier;49.90;12",
    "Souris;19.90;30",
    "Ecran;189.00;5",
    "Webcam;-10;4",
    "Tapis",
    "souris;25.00;3",
    "Casque;59.00;2",
]

# 1. Les lignes valides deviennent des produits ; les autres sont signalées.
print("--- 1. Chargement")
catalogue = Catalogue()
catalogue.charger(LIGNES)
print(len(catalogue), "produits")

# 2. L'affichage du catalogue est trié par prix.
print("--- 2. Catalogue, du moins cher au plus cher")
catalogue.afficher()

# # 3. Les valeurs absurdes sont refusées, les autres acceptées.
# print("--- 3. Données protégées")
# ecran = catalogue.chercher("ecran")
# ecran.prix = -50
# ecran.prix = 179.00
# ecran.reapprovisionner(0)
# ecran.reapprovisionner(3)
# print(ecran)

# # 4. Un panier n'accepte pas plus que le stock disponible.
# print("--- 4. Paniers")
# sara = Panier("Sara")
# sara.ajouter(catalogue.chercher("Clavier"), 1)
# sara.ajouter(catalogue.chercher("Souris"), 2)
# sara.ajouter(catalogue.chercher("Casque"), 5)
# print(sara)
# omar = Panier("Omar")
# omar.ajouter(catalogue.chercher("Souris"), 1)
# omar.ajouter(ecran, 1)
# print(omar)

# # 5. Additionner deux paniers donne un troisième panier.
# print("--- 5. Fusion")
# commun = sara + omar
# print(commun)
# print(len(sara), len(omar), len(commun))

# # 6. Valider une commande met à jour le stock, ou ne fait rien du tout.
# print("--- 6. Validation")
# commun.valider()
# print(len(commun))
# nadia = Panier("Nadia")
# karim = Panier("Karim")
# nadia.ajouter(catalogue.chercher("Casque"), 2)
# karim.ajouter(catalogue.chercher("Casque"), 1)
# karim.ajouter(catalogue.chercher("Clavier"), 1)
# nadia.valider()
# karim.valider()
# print(len(karim))

# # 7. Le catalogue reflète tout ce qui s'est passé.
# print("--- 7. Bilan")
# catalogue.afficher()
# print(Produit.compteur, "produits créés")
