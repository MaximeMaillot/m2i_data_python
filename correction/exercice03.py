# import math
from math import pi

h = float(input("Saisir la hauteur d'un cone : "))
r = float(input("Saisi le rayon d'un cone : "))

volume = (pi*r**2*h)/3

# print(f"volume : {volume:0.2f} m3")
print(f"volume : {round(volume, 2)} m3") # pour dupliquer la ligne : 'shift + alt + bas'