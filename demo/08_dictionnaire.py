toto : dict[str, int, str, bool] = {
    "prenom" : "Toto",
    "age" : 25,
    "email" : "toto@email.com",
    "isAdmin" : False
}

tata : dict[str, int, str, bool] = {
    "prenom" : "Tata",
    "age" : 28,
    "email" : "tata@email.com",
    "isAdmin" : True
}

# Pour accéder à la valeur, nous passons par la clé
print(toto["prenom"])
toto["age"] += 1

# Pour ajouter une clé/valeur
toto["phone"] = "060606060"

print(toto)

# Pour supprimer une clé/valeur
del toto["isAdmin"]

print(toto)

for value in toto.values():
    print(value)

for key in toto.keys():
    print(key)

print("="*50)

for key,value in toto.items():
    print(f"{key} : {value}")

annuaire = [toto, tata]

for personne in annuaire:
    print(f"===== {personne["prenom"]} =====")
    for key, value in personne.items():
        print(f"{key} : {value}")