annees = 0
capit_final = 0

while True:
    capital_initial = float(input("Veuillez saisir votre capital : "))
    if capital_initial < 0:
       print("Le capital doit être positif !")
    else:
       break


taux = int(input("Veuillez saisir votre taux : "))/100

while capit_final < capital_initial * 2:
  annees += 1
  capit_final = capital_initial * (1 + taux)**annees
  
print(f"Le capital doublera en {annees} années")