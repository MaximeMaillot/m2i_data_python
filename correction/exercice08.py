temp = float(input("Veuillez saisir une température : "))

if temp < 0 :
    print("Solide")
elif temp <= 100:
    print("Liquide")
else:
    print("Gazeux")

etat = "Solide" if (temp < 0) else (("Liquide") if (temp <= 100) else "Gazeux")
print(etat)

# variable = <valeur si vrai> if <condition> else <valeur si faux>