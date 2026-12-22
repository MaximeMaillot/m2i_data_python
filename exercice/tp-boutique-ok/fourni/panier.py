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
        res = f"Panier de {self.client} : {len(self)} article(s), {self.calculer_total():.2f} €"
        for row in self.panier:
            res += f"\n\t {row['quantite']} x {row['produit'].nom}"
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
            total += row["produit"].prix * row["quantite"]
        return round(total, 2)

    def ajouter(self, produit, quantite):
        if quantite <= 0:
            print("Erreur: On ne peut pas ajouter une quantité négative ou nulle")
        # print("Ajouter : ", produit.nom, quantite)
        found = False
        for row in self.panier:
            if row["produit"] == produit:
                found = True
                quantite_total = quantite + row["quantite"]
                if produit.peux_retirer(quantite_total):
                    row["quantite"] = quantite_total
                else:
                    print(
                        f"Stock insuffisant pour {produit.nom} : {produit.stock} disponible(s)"
                    )
        if not found:
            if produit.peux_retirer(quantite):
                self.panier.append({"produit": produit, "quantite": quantite})
            else:
                print(
                    f"Stock insuffisant pour {produit.nom} : {produit.stock} disponible(s)"
                )

    def valider(self):
        for row in self.panier:
            if not row["produit"].peux_retirer(row["quantite"]):
                print(
                    f"Commande de {self.client} refusée : stock insuffisant pour {row['produit'].nom}"
                )
                return False
        for row in self.panier:
            row["produit"].retirer(row["quantite"])
        self.panier.clear()
        print(f"Commande de {self.client} validée")
        return True
