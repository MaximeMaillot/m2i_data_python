class Etudiant:
    def __init__(self, nom):
        self.nom = nom
        self.notes = []

    def ajouter(self, note: int) -> None:
        self.notes.append(note)

    def moyenne(self) -> float | None:
        return (sum(self.notes) / len(self.notes)) if len(self.notes) > 0 else None
