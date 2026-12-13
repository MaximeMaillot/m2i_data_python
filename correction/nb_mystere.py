import random

def choisir_nombre_mystere(minimum, maximum):
    return random.randint(minimum, maximum)

def verifier_proposition(nombre_mystere, proposition):
    if proposition == nombre_mystere:
        print("Bravo ! Vous avez deviné le nombre mystère !")
        exit()
    elif proposition < nombre_mystere:
        return "Le nombre mystère est plus grand."
    else:
        return "Le nombre mystère est plus petit."

def jeu_nombre_mystere():
    print("Bienvenue dans le jeu du Nombre Mystère !")
    minimum = 1
    maximum = 100
    nombre_mystere = choisir_nombre_mystere(minimum, maximum)
    essais_restants = 5
    
    while essais_restants > 0:
        print(f"Il vous reste {essais_restants} essais.")
        proposition = int(input(f"Devinez le nombre mystère entre {minimum} et {maximum} : "))
        
        resultat = verifier_proposition(nombre_mystere, proposition)
        print(resultat)
        
        essais_restants -= 1
    
    if essais_restants == 0:
        print(f"Vous avez épuisé tous vos essais. Le nombre mystère était {nombre_mystere}.")

jeu_nombre_mystere()
