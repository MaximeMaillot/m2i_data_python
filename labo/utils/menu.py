from functools import partial

from labo.utils.maxime_utils import Validator, ask_user_input


def create_menu_row(keybind: int, title: str, function: partial) -> dict:
    return {"keybind": keybind, "title": title, "function": function}


def show_menu(menu: list, title: str) -> None:
    print(title)
    for m in menu:
        print(f"{m['keybind']}. {m['title']}")


def ask_user_for_menu_input(menu: list):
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
            return m["function"]()
    return None
