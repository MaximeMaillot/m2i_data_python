increment = 0

while increment < 10:
    increment += 1

    if increment == 3:
        continue # On passe à l'itération suivante, les instructions suivantes ne sont pas exécutées
    
    print(increment)

    if increment == 7:
        break # on arrête la boucle while directement sans faire les itérations suivantes

print("for :")

for i in range(1,11):
    print(i)

print("for avec pas de 2 :")
for i in range(1,11,2):
    print(i)


print("for avec pas de -1 :")
for i in range(300,280,-1): # itération avec un pas de -1, la fin doit être inférieur au début 
    print(i)

ma_chaine = "test"

for lettre in ma_chaine:
    print(lettre)