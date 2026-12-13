from functools import partial

from exercice.sujet_revision.exercice import (
    NiveauStock,
    niveau_stock,
    rechercher_produit,
    show_catalogue,
)
from labo.utils.maxime_utils import Validator, ask_user_input
from labo.utils.menu import create_menu_row, show_menu


## Inputs
def ask_user_for_product_name(catalogue, check_stock=True):
    validators = [
        Validator(
            lambda x: rechercher_produit(catalogue, x) is not None,
            "Le produit n'existe pas",
        )
    ]
    if check_stock:
        validators.append(
            Validator(
                lambda x: rechercher_produit(catalogue, x)["stock"] > 0,
                "Le produit est en rupture de stock",
            )
        )
    product_name = ask_user_input("Donnez le nom du produit : ", str, validators)
    product = rechercher_produit(catalogue, product_name)
    return product


def ask_user_for_product_quantity(product, check_stock=True):
    validators = [
        Validator(lambda x: x > 0, "On ne peut pas avoir un nombre de produit négatif")
    ]
    if check_stock:
        validators.append(
            Validator(
                lambda x: 0 < x <= product["stock"],
                f"Stock insuffisant, il reste {product['stock']}",
            )
        )
    quantity_asked = ask_user_input("Donnez la quantité  : ", int, validators)
    return quantity_asked


## Helpers
def add_product_to_cart(product_name: str, cart: dict, quantity_asked: int) -> None:
    if product_name in cart:
        cart[product_name] += quantity_asked
    else:
        cart[product_name] = quantity_asked


def modify_stock(catalogue, product_name, quantity):
    index = -1
    for i, product in enumerate(catalogue):
        if product["nom"].lower() == product_name.lower():
            index = i
            break
    if index >= 0:
        catalogue[index]["stock"] += quantity
    else:
        raise ValueError


def get_cart_raw_price(catalogue, cart):
    total = 0
    details = []
    for cart_key, cart_value in cart.items():
        for product in catalogue:
            if product["nom"].lower() == cart_key.lower():
                subtotal = product["prix"] * cart_value
                total += subtotal
                details.append(
                    {"nom": cart_key, "quantite": cart_value, "total": subtotal}
                )
    return total, details


def get_remise(raw_cart_price):
    return 5 if raw_cart_price >= 20 else 0


## Display functions
def display_cart_item(item, quantity) -> None:
    print(f"{item.capitalize()} | {quantity}")


def display_cart(cart: dict) -> None:
    print("----- PANIER ------")
    for key, value in cart.items():
        display_cart_item(key, value)


def display_product(product: dict) -> None:
    pass


def display_purchase_details_row(name, quantity, price) -> None:
    print(f"{name} | {quantity} => {price}€")


def display_purchase_details(
    purchase_details: dict, raw_price: float, remise: float, price: float
) -> None:
    print("---- Ticket ------")
    for item in purchase_details:
        display_purchase_details_row(item["nom"], item["quantite"], item["total"])
    print("----- Total -----")
    print(f"{raw_price}€ | remise : {remise}% => {price:.2f}€")


## Menu functions
def add_product_to_cart_menu(catalogue, cart):
    product = ask_user_for_product_name(catalogue)
    quantity_asked = ask_user_for_product_quantity(product)
    product_name = product["nom"]
    add_product_to_cart(product_name, cart, quantity_asked)
    modify_stock(catalogue, product_name, -quantity_asked)


def validate_order_menu(catalogue, cart):
    raw_cart_price, details = get_cart_raw_price(catalogue, cart)
    remise = get_remise(raw_cart_price)
    cart_price = round(raw_cart_price * (1 - remise / 100), 2)
    display_purchase_details(details, raw_cart_price, remise, cart_price)
    return {
        "action": "order_validated",
        "data": {"total": cart_price, "details": details},
    }


def show_cart_menu(cart):
    if cart:
        display_cart(cart)
    else:
        print("Panier vide")


def add_stock_to_catalogue_product_menu(catalogue):
    product = ask_user_for_product_name(catalogue, check_stock=False)
    quantity = ask_user_for_product_quantity(product, check_stock=False)
    modify_stock(catalogue, product["nom"], quantity)


def stock_alert_menu(catalogue):
    for product in catalogue:
        stock_level = niveau_stock(product["stock"])
        print(stock_level, NiveauStock.FAIBLE.value, NiveauStock.RUPTURE.value)
        if (
            stock_level == NiveauStock.FAIBLE.value
            or stock_level == NiveauStock.RUPTURE.value
        ):
            print(product)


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
    menu.append(create_menu_row(3, "Afficher le panier", partial(show_cart_menu, cart)))
    menu.append(
        create_menu_row(
            4, "Valider la commande", partial(validate_order_menu, catalogue, cart)
        )
    )
    menu.append(
        create_menu_row(
            5,
            "Réapprovisionner un produit",
            partial(add_stock_to_catalogue_product_menu, catalogue),
        )
    )
    menu.append(
        create_menu_row(6, "Alertes de stock", partial(stock_alert_menu, catalogue))
    )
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
                    "Choix invalide",
                )
            ],
        )
        for m in menu:
            if m["keybind"] == user_input:
                result = m["function"]()
                if result:
                    match result["action"]:
                        case "order_validated":
                            order_validated_data = result["data"]
                            ca += order_validated_data["total"]
                            cart.clear()


def main():
    IHM()


if __name__ == "__main__":
    main()
