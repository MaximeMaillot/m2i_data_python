import math

pop = int(input("Saisir la population : "))
tx_pct = float(input("Saisir le taux (%) : "))
pop_visee = int(input("Saisir la population visée : "))
annee = 0

while pop <= pop_visee:
    pop *= 1 + tx_pct/100
    annee += 1

print(f"La population dépasse la population visée à l'année {annee} ({math.floor(pop)})")