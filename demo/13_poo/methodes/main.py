from eleve import Eleve

thomas = Eleve("Thomas", 14)
omar = Eleve.depuis_texte("Omar;9")

print(thomas.nom, thomas.a_reussi())
print(omar.nom, omar.a_reussi())

print(Eleve.note_possible(25))
