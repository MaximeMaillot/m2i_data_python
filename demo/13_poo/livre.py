class Livre:
    def __init__(self, titre, auteur, pages):
        self.titre = titre
        self.auteur = auteur
        self.pages = pages
        self.page_actuelle = 0

    def lire(self, nombre):
        self.page_actuelle = self.page_actuelle + nombre

    def reste(self):
        return self.pages - self.page_actuelle
