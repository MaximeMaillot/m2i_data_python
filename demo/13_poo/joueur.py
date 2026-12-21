class Joueur:
    total = 0

    def __init__(self, pseudo):
        self.pseudo = pseudo
        Joueur.total += 1
        self.numero = Joueur.total

    def __str__(self):
        return f"{self.pseudo} - {self.numero}"
