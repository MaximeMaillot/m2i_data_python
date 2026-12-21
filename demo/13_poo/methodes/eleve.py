class Eleve:
    def __init__(self, nom, note):
        self.nom = nom
        self.note = note

    def a_reussi(self):
        return self.note >= 10

    @classmethod
    def depuis_texte(cls, texte):
        morceaux = texte.split(";")
        return cls(morceaux[0], int(morceaux[1]))

    @staticmethod
    def note_possible(note):
        return 0 <= note <= 20
