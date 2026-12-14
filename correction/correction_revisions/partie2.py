# ===== 2.1 Le tableau des prix =====
PRIX_CROISSANT = 1.10

# range(1, 11) va de 1 à 10 : la fin est exclue
for quantite in range(1, 11):
    print(f"{quantite} croissant(s) : {quantite * PRIX_CROISSANT:.2f} €")

print("Quantités paires :")
# Le 3e paramètre est le pas : on saute de 2 en 2
for quantite in range(2, 11, 2):
    print(f"{quantite} croissant(s) : {quantite * PRIX_CROISSANT:.2f} €")

# ===== 2.2 La quantité valide =====
quantite = int(input("Nombre de baguettes (1 à 50) : "))

# On redemande tant que la valeur est hors de l'intervalle
while quantite < 1 or quantite > 50:
    print("Quantité invalide")
    quantite = int(input("Nombre de baguettes (1 à 50) : "))

print(f"Quantité retenue : {quantite}")

# ===== 2.3 La caisse enregistreuse =====
total = 0
nb_articles = 0

while True:
    prix = float(input("Prix de l'article (0 pour terminer) : "))

    if prix == 0:
        break  # on sort de la boucle

    if prix < 0:
        print("Prix ignoré")
        continue  # on repart au début de la boucle sans compter cet article

    total += prix
    nb_articles += 1

print(f"{nb_articles} article(s), total : {total:.2f} €")
