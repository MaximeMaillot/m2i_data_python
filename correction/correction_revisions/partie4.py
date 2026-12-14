commandes = [3.50, 12.00, 7.80, 1.20, 25.40, 9.90]

# ===== 4.1 Manipuler la liste =====
print(f"Première : {commandes[0]}, dernière : {commandes[-1]}")  # -1 = dernier élément

commandes.append(14.60)          # ajoute à la fin
commandes.insert(0, 30.00)       # ajoute à l'index 0, donc en premier
commandes.extend([4.20, 6.30])   # ajoute plusieurs éléments d'un coup
commandes.remove(1.20)           # retire la première occurrence de cette valeur

montant_retire = commandes.pop(2)  # retire l'élément à l'index 2 et le renvoie
print(f"Commande retirée : {montant_retire}")

print(commandes)  # [30.0, 3.5, 7.8, 25.4, 9.9, 14.6, 4.2, 6.3]

# ===== 4.2 Statistiques sans fonctions toutes faites =====
total = 0
plus_chere = commandes[0]  # on part du premier élément comme référence
nb_grosses = 0

for montant in commandes:
    total += montant
    if montant > plus_chere:
        plus_chere = montant
    if montant > 10:
        nb_grosses += 1

print(f"Total : {total:.2f} €")
print(f"Plus chère : {plus_chere:.2f} €")
print(f"Commandes > 10 € : {nb_grosses}")


# ===== 4.3 Une fonction qui retourne plusieurs valeurs =====
def statistiques(montants: list) -> tuple:
    total = 0
    maximum = montants[0]
    for montant in montants:
        total += montant
        if montant > maximum:
            maximum = montant
    moyenne = total / len(montants)
    return total, moyenne, maximum  # tuple packing


# Unpacking : chaque valeur du tuple va dans sa variable
total, moyenne, maximum = statistiques(commandes)
print(f"Total : {total:.2f} €, moyenne : {moyenne:.2f} €, max : {maximum:.2f} €")

# _ récupère la moyenne dont on n'a pas besoin
total, _, maximum = statistiques(commandes)
print(f"Total : {total:.2f} €, max : {maximum:.2f} €")
