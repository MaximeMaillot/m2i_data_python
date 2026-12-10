from functools import partial


def create_menu_row(keybind: int, title: str, function: partial) -> dict:
    return {"keybind": keybind, "title": title, "function": function}


def show_menu(menu: list, title: str) -> None:
    print(title)
    for m in menu:
        print(f"{m['keybind']}. {m['title']}")
