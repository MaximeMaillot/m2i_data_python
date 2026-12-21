class Rectangle:
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.hauteur * self.largeur

    def perimetre(self):
        return (self.hauteur + self.largeur) * 2
