from chien import Chien
from joueur import Joueur
from lampe import Lampe
from livre import Livre

print(" === Demo 1 avec Chien : simple class + methode ===")
print()
rex = Chien("Rex", 13)
bella = Chien("Bella", 8)

print(rex.age)

rex.vieilir()

print(rex.nom, rex.age)

print()

print(" === Demo 2 avec Livre: simple class + methode ===")

print()

dune = Livre("Dune", "Herbert", 400)
avengers = Livre("Doomsday", "Stan Lee", 500)

dune.lire(50)
dune.lire(30)

print(dune.titre, "reste", dune.reste(), "pages")

print(avengers.titre, "reste", avengers.reste(), "pages")

print()

print(
    " === Demo 3 avec Lampe: simple class + methode + sans toucher attribut directement ==="
)

print()

salon = Lampe("Salon")
cuisine = Lampe("Cuisine")

salon.appuyer()
print(salon.etat())

print(cuisine.etat())

salon.appuyer()
print(salon.etat())

print()

print(
    " === Demo 3 avec Lampe: simple class + methode + sans toucher attribut directement + attribut class ==="
)

print()

a = Joueur("Neo")
b = Joueur("Zed")

print(a)
print(a.pseudo, a.numero)
print(b.pseudo, b.numero)
