age = int(input("Veuillez saisir l'age de votre enfant : "))

if age < 0:
    print("L'age ne peut être négatif")
    exit()
elif 3 <= age <= 6:
    cat = "Baby"
elif 7 <= age <= 8:
    cat = "Poussin"
elif 9 <= age <= 10:
    cat = "Pupille"
elif 11 <= age <= 12:
    cat = "Minime"
elif 13 <= age <= 17:
    cat = "Cadet"
else:
    print("Votre enfant est hors categorie")
    exit()

print(f"Votre enfant est dans la catégorie {cat}")