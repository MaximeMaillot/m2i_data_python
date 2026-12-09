a = 15
b = 9

c = a

print("AVANT :")
print("a =", a)
print("b =", b)

a = b
b = c

print("APRES :")
print("a =", a)
print("b =", b)

del c
# print(c)
