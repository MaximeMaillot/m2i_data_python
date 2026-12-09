nb_max = None

for i in range (1,7):
  nb = int(input('Veuillez saisir un nombre :'))
  if i == 1:
    nb_max = nb
  if nb > nb_max:
    nb_max = nb
    
print(f"Le nombre maximum est {nb_max}")