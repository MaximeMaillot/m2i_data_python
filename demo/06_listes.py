# Pour instancier une liste on utilise les []
#           0  1  2    3      4           5
ma_liste = [1, 2, 3, "Test", True, ["a", "b", "c"]]

print(ma_liste)
# Afficher un élément de ma liste :
print(ma_liste[5])
print(ma_liste[5][1], ma_liste[1])
#  pour afficher le dernier élément de ma liste
print(ma_liste[-1])

# Pour remplacer une valeur :
ma_liste[4] = "Toto"
print(ma_liste)

ma_liste.append(10)
print(ma_liste)

# Pour ajouter à un emplacement donné :
ma_liste.insert(1, "insert")
print(ma_liste)
# print(len(ma_liste[6])-1)

# Pour ajouter une liste d'élément :
ma_liste[6].extend(["d", "e", "f"])
print(ma_liste)

# Même chose : 
ma_liste2 = ["test", "test"]
print(ma_liste + ma_liste2)

# Pour retirer un élément avec l'index :
test = ma_liste.pop(1)
print(ma_liste)
print(test)
# Retourner l'index d'un element :
print(ma_liste.index("Test"))

# Pour retirer un élément via la valeur (uniquement le premier qui correspond)
ma_liste.remove("Toto")

ma_liste3 = [1, "Toto", 3, "Toto", "Toto", ["a", "b", "c"]]

print("-" * 50)

for item in ma_liste3.copy():
    if item == "Toto":
        idx = ma_liste3.index(item)
        ma_liste3.pop(idx)

print(ma_liste3)
