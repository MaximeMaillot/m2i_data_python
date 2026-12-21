class Joueur:
    def __init__(self, nom, points=0):
        self.nom = nom
        self.points = points

    def marquer(self):
        self.points += 1
