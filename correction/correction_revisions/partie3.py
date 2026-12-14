# ===== 3.1 Calculer un prix =====
def calculer_prix(prix_unitaire: float, quantite: int, remise: float = 0) -> float:
    # remise vaut 0 par défaut : le paramètre est donc facultatif
    total = prix_unitaire * quantite
    return total * (1 - remise / 100)  # 10 % de remise => on garde 90 %


print(calculer_prix(1.20, 5))      # 6.0
print(calculer_prix(1.20, 5, 10))  # 5.4


# ===== 3.2 Le niveau de stock =====
def niveau_stock(quantite: int) -> str:
    if quantite == 0:
        return "RUPTURE"  # le return arrête la fonction, pas besoin de else
    if quantite < 10:
        return "FAIBLE"
    return "OK"


print(niveau_stock(0))   # RUPTURE
print(niveau_stock(4))   # FAIBLE
print(niveau_stock(30))  # OK


# ===== 3.3 Le nombre de boîtes =====
def nombre_boites(quantite: int, taille_boite: int = 6) -> int:
    boites = quantite // taille_boite
    # S'il reste des articles, il faut une boîte de plus
    if quantite % taille_boite != 0:
        boites += 1
    return boites


print(nombre_boites(12))     # 2
print(nombre_boites(13))     # 3
print(nombre_boites(13, 4))  # 4
