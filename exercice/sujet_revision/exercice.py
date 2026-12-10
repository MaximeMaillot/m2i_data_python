from labo.utils.maxime_utils import Validator, ask_user_input


## 1.1
def buy_baguettes() -> None:
    baguette_price = 1.2
    firstname = ask_user_input("Quel est votre prénom ? ")
    nb_baguettes = ask_user_input(
        "Combien de baguettes voulez-vous ? ",
        int,
        [
            Validator(
                lambda x: x > 0,
                "Je ne peux pas vous vendre un nombre de baguettes négatif ou nul...",
            )
        ],
    )
    price = nb_baguettes * baguette_price
    print(
        f"Merci {firstname.capitalize()}, {nb_baguettes} baguette(s) pour {price:.2f}"
    )


# buy_baguettes()

## 1.2
import math


def buy_croissants() -> None:
    nb_croissants = ask_user_input(
        "Combien de croissants voulez-vous ? ",
        int,
        [
            Validator(
                lambda x: x > 0,
                "Je ne peux pas vous vendre un nombre de croissants négatif ou nul.",
            )
        ],
    )
    print(
        f"{math.floor(nb_croissants / 6)} boîte(s) pleine(s) et {nb_croissants % 6} croissant(s) en vrac"
    )


# buy_croissants()

## 1.3
from enum import Enum

FidelityLevel = Enum(
    "Fidelity", [("OR", "Or"), ("ARGENT", "Argent"), ("BRONZE", "Bronze")]
)


def get_fidelity_level(fidelity: int) -> str:
    if fidelity < 50:
        return FidelityLevel.BRONZE
    if fidelity < 100:
        return FidelityLevel.ARGENT
    else:
        return FidelityLevel.OR


def is_discount_eligible(price: float, fidelity_level: str) -> bool:
    return (fidelity_level == FidelityLevel.OR and price > 20) or price > 50


def buy_with_fidelity() -> None:
    discount = 0
    nb_fidelity = ask_user_input(
        "Combien de points de fidélité avez-vous ?",
        int,
        [
            Validator(
                lambda x: x >= 0,
                "Vous ne pouvez pas avoir un nombre de points de fidélité négatif.",
            )
        ],
    )
    order_price = ask_user_input(
        "De quel montant est votre commande ?",
        float,
        [
            Validator(
                lambda x: x > 0,
                "Vous ne pouvez pas avoir une commande avec un montant négatif ou nul.",
            )
        ],
    )
    fidelity_level = get_fidelity_level(nb_fidelity)
    has_discount = is_discount_eligible(order_price, fidelity_level)
    if has_discount:
        discount = 0.1
    print(
        f"Vous êtes {FidelityLevel(fidelity_level).value}, vous avez une réduction de {(discount * 100)}%, votre total est de : {round(order_price * (1 - discount), 2):.2f}€"
    )


# buy_with_fidelity()


## 2.1
def show_croissant_prices(start: 1, end: 11, pas: int = 1):
    croissant_price = 1.1
    for i in range(start, end, pas):
        print(f"{i} croissant(s) : {(croissant_price * i):.2f} €")


# show_croissant_prices()
# show_croissant_prices(2, 11, 2)


## 2.2
def valid_quantity():
    ask_user_input(
        "Donnez une quantité de baguettes : ",
        int,
        [Validator(lambda x: x > 0 and x <= 50, "Quantité invalide")],
    )


# valid_quantity()


## 2.3
def ask_articles_price():
    price_total = 0
    article_count = 0
    while True:
        article_price = float(input("Quel est le prix de l'article ? "))
        if article_price == 0:
            break
        elif article_price < 0:
            print("Prix ignoré")
            continue
        price_total += article_price
        article_count += 1
    print(f"{article_count} article comptés pour un prix total de {price_total}€")


# ask_articles_price()


## 3.1
def calculer_prix(prix_unitaire: float, quantite: int, remise: float = 0):
    return prix_unitaire * quantite * (1 - remise / 100)


# print(calculer_prix(1.20, 5))  # 6.0
# print(calculer_prix(1.20, 5, 10))  # 5.4

## 3.2
NiveauStock = Enum(
    "NiveauStock", [("RUPTURE", "RUPTURE"), ("FAIBLE", "FAIBLE"), ("OK", "OK")]
)


def niveau_stock(quantite: int) -> str:
    if quantite == 0:
        return NiveauStock.RUPTURE.value
    if quantite < 10:
        return NiveauStock.FAIBLE.value
    return NiveauStock.OK.value


# print(niveau_stock(25))
# print(niveau_stock(5))
# print(niveau_stock(0))


## 3.3
def nombre_boites(quantite, taille_boite=6):
    return math.ceil(quantite / taille_boite)


# print(nombre_boites(12))  # 2
# print(nombre_boites(13))  # 3
# print(nombre_boites(13, 4))  # 4


## 4.1
def show_extremities(commandes):
    print(commandes[0], commandes[-1])


def add_commande(commandes, commande):
    commandes.append(commande)


def add_commande_first(commandes, commande):
    commandes.insert(0, commande)


def add_multiples_commandes(commandes, new_commandes):
    commandes.extend(new_commandes)


def cancel_commande(commandes, commande):
    commandes.remove(commande)


def pop_commande(commandes, index):
    commandes.pop(index)


def manipulate_list(commandes):
    show_extremities(commandes)
    add_commande(commandes, 14.6)
    add_commande_first(commandes, 30)
    add_multiples_commandes(commandes, [4.2, 6.3])
    cancel_commande(commandes, 1.2)
    pop_commande(commandes, 2)
    print(commandes)


commandes = [3.50, 12.00, 7.80, 1.20, 25.40, 9.90]
# manipulate_list(commandes)


## 4.2
def custom_sum(numbers: list):
    total = 0
    for number in numbers:
        total += number
    return total


def custom_max(numbers: list):
    max = numbers[0]
    for number in numbers[1:]:
        if number > max:
            max = number
    return max


def custom_min(numbers: list):
    min = numbers[0]
    for number in numbers[1:]:
        if number < min:
            min = number
    return min


# print(commandes)
# print(custom_sum(commandes))
# print(custom_max(commandes))
# print(custom_min(commandes))


def statistiques(montants):
    return sum(montants), sum(montants) / len(montants), max(montants)


# total, moyenne, maximum = statistiques(commandes)
# print(total, moyenne, maximum)
# total, _, maximum = statistiques(commandes)


## 5.1
def product_manipulation():
    produit = {"nom": "Eclair", "prix": 2.80, "stock": 8, "categorie": "patisserie"}
    print(f"{produit['nom']} : {produit['prix']}€")
    produit["prix"] *= 1.05
    produit["bio"] = True
    del produit["categorie"]
    for key, value in produit.items():
        print(key, value)


# product_manipulation()


## 5.2
def show_catalogue(catalogue):
    for item in catalogue:
        print(
            f"{item['nom']} | {item['prix']:.2f} | stock : {item['stock']} ({niveau_stock(item['stock'])})"
        )


def catalogue_manipulation():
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
    catalogue_total = 0
    show_catalogue()
    for item in catalogue:
        catalogue_total += item["prix"] * item["stock"]
    print("recherche_produit", rechercher_produit(catalogue, "Croissant"))
    print("recherche_produit", rechercher_produit(catalogue, "Croi"))
    print("catalogue_count", catalogue_count(catalogue))


def rechercher_produit(catalogue, nom) -> dict | None:
    for item in catalogue:
        if item["nom"].lower() == nom.lower():
            return item
    return None


## 5.3
def catalogue_count(catalogue: list):
    products_count_dict = {}
    for item in catalogue:
        if item["categorie"] in products_count_dict:
            products_count_dict[item["categorie"]] += 1
        else:
            products_count_dict[item["categorie"]] = 1
    return products_count_dict


# catalogue_manipulation()

## 6.1
from functools import partial

from labo.utils.menu import create_menu_row, show_menu


def add_product_to_cart_menu(catalogue, cart):
    product_name = ask_user_input(
        "Donnez le nom du produit : ",
        str,
        [
            Validator(
                lambda x: (
                    (prod := rechercher_produit(catalogue, x)) is not None
                    and prod["stock"] > 0
                ),
                "Le produit n'existe pas ou est en rupture de stock",
            ),
        ],
    )
    product = rechercher_produit(catalogue, product_name)
    quantity_asked = ask_user_input(
        "Donnez la quantité du produit que vous souhaitez acheter : ",
        int,
        [
            Validator(
                lambda x: 0 < x <= product["stock"],
                f"Stock insuffisant, il reste {product['stock']}",
            )
        ],
    )
    add_product_to_cart(product_name, cart, quantity_asked)
    remove_product_from_stock(catalogue, product_name, quantity_asked)


def add_product_to_cart(product_name: str, cart: dict, quantity_asked: int) -> None:
    if product_name in cart:
        cart[product_name] += quantity_asked
    else:
        cart[product_name] = quantity_asked


def remove_product_from_stock(catalogue, product_name: str, quantity: int):
    index = -1
    for i, dic in enumerate(catalogue):
        if dic["nom"].lower() == product_name.lower():
            index = i
            break
    if index >= 0:
        catalogue[index]["stock"] -= quantity
    else:
        raise ValueError


def validate_order_menu(catalogue, cart):
    raw_cart_price, details = get_cart_raw_price(catalogue, cart)
    remise = 0
    if raw_cart_price >= 20:
        remise = 5
    print(details, remise, raw_cart_price)
    return {
        "action": "order_validated",
        "value": raw_cart_price * (1 - remise / 100),
    }


def get_cart_raw_price(catalogue, cart):
    total = 0
    details = []
    for cart_key, cart_value in cart.items():
        for product in catalogue:
            if product["nom"] == cart_key:
                subtotal = product["prix"] * cart_value
                total += subtotal
                details.append(
                    {"nom": cart_key, "quantite": cart_value, "total": subtotal}
                )
    return total, details


def show_cart_menu(cart, catalogue):
    if cart:
        print(cart)
    else:
        print("Panier vide")


def create_menu(catalogue, cart):
    menu = []
    menu.append(
        create_menu_row(1, "Afficher le catalogue", partial(show_catalogue, catalogue))
    )
    menu.append(
        create_menu_row(
            2,
            "Ajouter un produit au panier",
            partial(add_product_to_cart_menu, catalogue, cart),
        )
    )
    menu.append(
        create_menu_row(
            3, "Afficher le panier", partial(show_cart_menu, cart, catalogue)
        )
    )
    menu.append(
        create_menu_row(
            4, "Valider la commande", partial(validate_order_menu, catalogue, cart)
        )
    )
    # menu.append(create_menu_row(5, "Réapprovisionner un produit", partial()))
    # menu.append(create_menu_row(6, "Alertes de stock", partial()))
    menu.append(create_menu_row(0, "Quitter", partial(exit)))
    return menu


## IHM
def IHM() -> None:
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
    cart = {}
    ca = 0
    menu = create_menu(catalogue, cart)
    show_menu(menu, "-- Caisse enregistreuse --")
    while True:
        user_input = ask_user_input(
            "Entrez une valeur du menu : ",
            int,
            [
                Validator(
                    lambda x: any(m["keybind"] == x for m in menu),
                    "Entrez une valeur présente dans le menu",
                )
            ],
        )
        for m in menu:
            if m["keybind"] == user_input:
                result = m["function"]()
                if result:
                    match result["action"]:
                        case "order_validated":
                            ca += result["value"]
                            cart = {}


IHM()
