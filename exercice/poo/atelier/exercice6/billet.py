class Billet:
    billet_count = 0

    def __init__(self):
        Billet.billet_count += 1
        self.numero = Billet.billet_count

    def __str__(self):
        return str(self.numero)
