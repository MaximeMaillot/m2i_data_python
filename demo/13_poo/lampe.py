class Lampe:
    coucou = 10

    def __init__(self, piece):
        self.piece = piece
        self.allumee = False

    def appuyer(self):
        self.allumee = not self.allumee

    def etat(self):
        if self.allumee:
            return f"{self.piece} allumée"
        return f"{self.piece} éteinte"
