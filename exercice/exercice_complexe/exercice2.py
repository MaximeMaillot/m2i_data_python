from exercice.sujet_revision.cash_register import modify_stock
from exercice.sujet_revision.exercice import show_catalogue

catalogue = [
    {"nom": "Baguette", "prix": 1.20, "stock": 40, "categorie": "pain"},
    {"nom": "Pain complet", "prix": 2.10, "stock": 0, "categorie": "pain"},
    {"nom": "Croissant", "prix": 1.10, "stock": 25, "categorie": "viennoiserie"},
    {
        "nom": "Pain au chocolat",
        "prix": 1.30,
        "stock": 20,
        "categorie": "viennoiserie",
    },
    {"nom": "Eclair", "prix": 2.80, "stock": 8, "categorie": "patisserie"},
    {
        "nom": "Tarte aux pommes",
        "prix": 3.50,
        "stock": 5,
        "categorie": "patisserie",
    },
]


def main():
    print("--- Catlogue de base ---")
    show_catalogue(catalogue)
    modify_stock(catalogue, "eclair", 10)
    print("--- Catalogue avec 10 éclairs en plus ---")
    show_catalogue(catalogue)
    modify_stock(catalogue, "baguette", -10)
    print("--- Catalogue avec 10 baguettes en moins ---")
    show_catalogue(catalogue)


if __name__ == "__main__":
    main()
