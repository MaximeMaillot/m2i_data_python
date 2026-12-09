age = int(input("age : "))

if age >= 21: # la condition est évaluée à l'entrée du bloc
    print("Vous êtes majeur aux USA !")
elif age >= 18: # La condition est evaluée seulement si la condition précedente est fausse
    print("Vous êtes majeur en france")
else: # le chemin par défaut si aucune condition n'est vraie
    print("Vous êtes mineur")

print("test")