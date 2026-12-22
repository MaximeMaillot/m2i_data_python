from produit import Produit


class Catalogue:
    def __init__(self):
        self.produits = set()

    def ajouter_produit(self, produit):
        if produit.is_valid():
            for p in self.produits:
                if p == produit:
                    print(f"Doublon refusé : {produit.nom}")
                    return
            self.produits.add(produit)
        else:
            print(f"Erreur : Produit invalid ({produit.nom})")

    def charger(self, produits):
        for str_produit in produits:
            produit = Produit.from_text(str_produit)
            if produit is None:
                print(f"Ligne ignorée : {str_produit}")
            else:
                self.ajouter_produit(produit)

    def afficher(self):
        for produit in sorted(self.produits):
            print(produit)

    def chercher(self, nom):
        for produit in self.produits:
            if produit.nom.lower() == nom.lower():
                return produit
        return None

    def __len__(self):
        return len(self.produits)
