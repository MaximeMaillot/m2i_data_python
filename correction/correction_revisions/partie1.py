# ===== 1.1 Le ticket rapide =====
PRIX_BAGUETTE = 1.20

prenom = input("Prénom du client : ")
nb_baguettes = int(input("Nombre de baguettes : "))  # input renvoie toujours un str, on convertit

total = PRIX_BAGUETTE * nb_baguettes
print(f"Merci {prenom}, {nb_baguettes} baguette(s) pour {total:.2f} €")

# ===== 1.2 Les boîtes de viennoiseries =====
TAILLE_BOITE = 6

nb_croissants = int(input("Croissants : "))

boites_pleines = nb_croissants // TAILLE_BOITE  # division entière : combien de boîtes complètes
reste = nb_croissants % TAILLE_BOITE            # modulo : ce qui ne rentre pas dans une boîte
print(f"{boites_pleines} boîte(s) pleine(s) et {reste} croissant(s) en vrac")

# ===== 1.3 La carte de fidélité =====
points = int(input("Points de fidélité : "))
montant = float(input("Montant de la commande : "))

# On teste du plus grand au plus petit : le premier qui est vrai gagne
if points >= 100:
    niveau = "Or"
elif points >= 50:
    niveau = "Argent"
else:
    niveau = "Bronze"

print(f"Niveau : {niveau}")

# Les parenthèses rendent la condition lisible : (Or ET > 20) OU (> 50)
if (niveau == "Or" and montant > 20) or montant > 50:
    montant = montant * 0.9  # 10 % de remise
    print("Remise de 10 % appliquée")

print(f"À payer : {montant:.2f} €")
