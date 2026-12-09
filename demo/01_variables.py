# print => affiche un message dans la console
print("Hello world")

ma_variable : int = 3 # snake_case
# maVariable => camelCase
# MaVariable => PascalCase

print(ma_variable)

ma_variable2 = ma_variable + 1

print(ma_variable2)

ma_variable = 5

print(ma_variable2)

var : int = 23
print(type(var))
var : float = 23.0
print(type(var))
var : str = "test"
print(type(var))
var : bool = True
print(type(var))

# si je veux commenter j'utilise le # 
# pour commenter/decommenter rapidement j'utilise 'ctrl + :'

"""
Commentaire 
    sur 
        plusieurs lignes
"""

# ma_recuperation = input("Veuillez saisir une valeur : ")
# print(type(ma_recuperation))
# print("Vous avez saisi :", ma_recuperation, "comme valeur")
# print(f"Vous avez saisi : {ma_recuperation} comme valeur")

valeur_a = float(input("Veuillez saisir une valeur a : "))
valeur_b = float(input("veuillez saisir une valeur b : "))

print(f"vous avez saisi comme valeur a : {valeur_a} et comme valeur b : {valeur_b}")
print(valeur_a + valeur_b)

resultat = valeur_a + valeur_b
print(type(resultat), resultat)

var = str(valeur_a)