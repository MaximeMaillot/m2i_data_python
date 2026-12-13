def nom_complet(prenom = "John", nom = "Doe"):
    # return prenom + " " + nom
    return f"{prenom} {nom}"


print(f"Le nom complet est {nom_complet()}")
print(f"Le nom complet est {nom_complet('Toto', 'Tata')}")

def soustraction(a = 0, b = 0):
    print(f"Je soustrait {a} et {b}")
    return a - b

resultat_1 = soustraction(10, 8)
print(resultat_1)

resultat_2 = soustraction(10)
print(resultat_2)

resultat_3 = soustraction(b=10)
print(resultat_3)

def quelle_heure(heure : str = "12h00"):
    print(f"Il est {heure}")

quelle_heure()
quelle_heure("14h00")

def compter_lettre_a(sequence):
    count = 0
    for letter in sequence:
        print(letter)
        if letter == 'a':
            count += 1
    return count

print(compter_lettre_a("abba"))
print(compter_lettre_a("mixer"))

print("abba".count("a"))