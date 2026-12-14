# tuple packing => on se sert d'un tuple pour retourner plusieurs valeurs
mon_tuple = 1, 2, 3, 4, 5

print(type(mon_tuple))
print(mon_tuple)

# unpacking : on decoupe notre tuple en plusieurs variables
var1, var2, var3, var4, var5 = mon_tuple

print(var1)

def recuperer_nombre_carre(nombre):
    return nombre, nombre**2

nombre, carre = recuperer_nombre_carre(5)

print(nombre)
print(carre)

# la variable '_' dans python sert à se débarasser de valeurs inutiles
var1, var2, _, _, var5 = mon_tuple

for _ in range(1,11):
    print("test")