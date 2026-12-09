# Solution 1 :

# age = int(input("Votre age : "))
# salaire = int(input("Votre salaire : "))
# exp = int(input("Votre expérience : "))

# if age < 30:
#     print("trop jeune")
# elif salaire > 40000:
#     print("Salaire trop élevé")
# elif exp < 5 :
#     print("Manque d'expérience")
# else:
#     print("Bienvenue dans l'entreprise !")

# Solution 2 :

age = int(input("Votre age : "))

if age >= 30:
    salaire = int(input("Votre salaire : "))
    if salaire <= 40000:
        exp = int(input("Votre expérience : "))
        if exp >= 5:
            print("Bienvenue dans l'entreprise !")
        else:
            print("Manque d'expérience")
    else:
        print("Salaire trop élevé")
else:
    print("trop jeune")