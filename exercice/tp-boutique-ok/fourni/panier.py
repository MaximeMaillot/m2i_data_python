class Panier:
    def __init__(self, client):
        self.client = client
        self.panier = []

    def __len__(self):
        quantite_total = 0
        for row in self.panier:
            quantite_total += row["quantite"]
        return quantite_total

    def __str__(self):
        res = f"{self.client} | {len(self)} pour un total de {self.calculer_total()}€"
        for row in self.panier:
            res += f"\n\t {row['quantite']} | {row['produit']}"
        return res

    def __add__(self, panier):
        new_panier = Panier(f"{self.client} + {panier.client}")
        for row in self.panier:
            new_panier.ajouter(row["produit"], row["quantite"])
        for row in panier.panier:
            new_panier.ajouter(row["produit"], row["quantite"])
        return new_panier

    def calculer_total(self):
        total = 0
        for row in self.panier:
            total += row["produit"].prix
        return total

    def ajouter(self, produit, quantite):
        if quantite <= 0:
            print("Erreur: On ne peut pas ajouter une quantité négative ou nulle")
        for row in self.panier:
            if row["produit"] == produit:
                quantite_total = quantite + row["quantite"]
                if produit.peux_retirer(quantite_total):
                    row["quantite"] = quantite_total
                else:
                    print("Erreur : Quantite insuffisante")
        if produit.peux_retirer(quantite):
            self.panier.append({"produit": produit, "quantite": quantite})

    def valider(self):
        pass
