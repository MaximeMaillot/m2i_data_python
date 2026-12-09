def fizz_buzz():
    for i in range (1,101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

def fizz_buzz_params(nombre : int):
    for i in range (1,nombre):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

def bonjour(prenom : str, nom : str):
    print(f"Bonjour {prenom} {nom}")

bonjour("Toto", "Tata")

def bonjour_defaut(prenom, nom = "Défaut"): # nom est faculatif
    print(f"Bonjour {prenom} {nom}")

bonjour_defaut("Toto", "Tata")

resultat = 10 # variable global

def addition(a,b):
    print(f"Je fait une addition de {a} + {b}")
    resultat = a + b # variable local
    print(f"variable local resultat = {resultat}")
    return resultat

# addition(25, 30)
resultat = addition(25, 30)
print(f"variable global resultat = {resultat}")

# Mauvaise pratique
a = 10
def fonction():
    global a
    a += 1

# Bonne pratique 
a = 10

def fonction(a):
    a += 1
    return a

a = fonction(a)