import math

print(math.pi)
# opérateurs arithmétiques
print(5 * 5)
print("-" * 30)
print(5 / 3) # division classique
print(5 // 3) # division entière (int renvoyé)
print(5 % 3) # reste de la division (modulo)
print(2 ** 10) # 2 puissance de 10

var_a = 2 

var_a = var_a * 2
# même chose :
var_a *= 2 # opérateur unaire
var_a += 1
# var_a++

# opérateurs de comparaison
print(21 > 5) # supérieur à
print(21 < 5) # inférieur à
print(21 <= 5) # inférieur ou égal à
print(21 >= 5) # supérieur ou égal à
print(21 == 5) # égal à
print(21 != 5) # différent de

# opérateurs logiques
print((25 > 5) and (125 != 2)) # True (ET)
print((25 > 5) or (125 == 2)) # True (OU)

print((25 > 5) ^ (125 != 2)) # False (ou exclusif XOR)

print(not True) # inversion donc False ici