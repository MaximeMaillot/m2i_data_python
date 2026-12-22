class Produit:
    compteur = 0

    def __init__(self, nom, prix, stock):
        Produit.compteur += 1
        self.nom = nom
        self._prix = prix
        self.prix = prix
        self._stock = stock
        self.stock = stock
        self.ref = Produit.compteur

    @classmethod
    def from_text(cls, text):
        morceaux = text.split(";")
        if len(morceaux) < 3:
            return None
        (nom, prix, stock) = morceaux
        if float(prix) <= 0 or int(stock) < 0:
            return None
        return cls(nom, prix, stock)

    @property
    def nom(self):
        return self._nom

    @nom.setter
    def nom(self, nouveau_nom):
        self._nom = nouveau_nom

    @property
    def prix(self):
        return self._prix

    @prix.setter
    def prix(self, nouveau_prix):
        if float(nouveau_prix) > 0:
            self._prix = float(nouveau_prix)
        else:
            print(f"Prix refusé pour {self.nom} :  {nouveau_prix}")

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, nouveau_stock):
        if int(nouveau_stock) >= 0:
            self._stock = int(nouveau_stock)
        else:
            print(f"Erreur : Stock négatif ({nouveau_stock})")

    def __str__(self):
        return f"#{self.ref} {self.nom} - {self.prix:.2f} € (stock : {self.stock})"

    def __eq__(self, produit):
        return self.nom.lower() == produit.nom.lower()

    def __lt__(self, produit):
        return self.prix < produit.prix

    def __hash__(self):
        return id(self)

    def is_valid(self):
        return self.prix is not None and self.stock is not None

    def reapprovisionner(self, quantite):
        if quantite > 0:
            self.stock += quantite
        else:
            print(f"Quantité refusée : {quantite}")

    def retirer(self, quantite):
        if self.peux_retirer(quantite):
            self.stock -= quantite
            return True
        return False

    def peux_retirer(self, quantite):
        return self.stock >= quantite
