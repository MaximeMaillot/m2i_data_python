class Chien:
    def __init__(self, nom, age=0):
        self.nom = nom
        self.age = age

    def vieillir(self):
        self.age += 1

    def __str__(self):
        return f"{self.nom} {self.age}"
