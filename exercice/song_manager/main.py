import json
import os
from functools import partial

from labo.utils.maxime_utils import Validator, ask_user_input
from labo.utils.menu import ask_user_for_menu_input, create_menu_row, show_menu


## Utils
def ask_song_details(nullable: bool = False) -> dict:
    str_validator = Validator(lambda x: len(x) > 0, "Le champ ne peut pas être vide.")
    score_validator = Validator(
        lambda x: 0 <= x <= 5, "Le score ne peut être qu'entre 0 et 5."
    )
    song: dict = {}
    questions = (
        ("title", "Titre de la chanson : ", str, [str_validator]),
        ("artist", "Artiste de la chanson : ", str, [str_validator]),
        ("category", "Catégorie de la chanson : ", str, [str_validator]),
        ("score", "Score de la chanson (sur 5) : ", float, [score_validator]),
    )
    for key, prompt, caster, validators in questions:
        value = ask_user_input(prompt, caster, validators=validators, nullable=nullable)
        if value is not None:
            song[key] = value
    return song


def ask_index(songs: list[dict]) -> int:
    return ask_user_input(
        "Entrez l'index de la chanson que vous souhaitez modifier : ",
        int,
        [Validator(lambda x: x >= 0 and x < len(songs), "Entrez un index existant")],
    )


## Crud
def add_song(songs: list[dict], song: dict) -> None:
    songs.append(song)


def edit_song(songs: list[dict], song: dict, index: int) -> None:
    songs[index] = songs[index] | song


def delete_song(songs: list[dict], index: int) -> None:
    songs.pop(index)


## Menu
def add_song_menu(songs: list[dict]) -> None:
    song: dict = ask_song_details()
    add_song(songs, song)


def show_songs_menu(songs: list[dict]):
    for idx, song in enumerate(songs):
        print(
            f"{idx} : [{song['category']}] {song['title']} de {song['artist']} a un score de {song['score']:.2f}"
        )


def edit_song_menu(songs: list[dict]) -> None:
    if len(songs) == 0:
        print("No songs")
        return
    index = ask_index(songs)
    print(
        "Entrez les valeurs à modifier (champ vide si vous voulez laisser la valeur actuelle)"
    )
    song: dict = ask_song_details(nullable=True)
    edit_song(songs, song, index)


def delete_song_menu(songs: list[dict]) -> None:
    if len(songs) == 0:
        print("No songs")
        return
    index = ask_user_input(
        "Entrez l'index de la chanson que vous souhaitez supprimer : ",
        int,
        [Validator(lambda x: x >= 0 and x < len(songs), "Entrez un index existant")],
    )
    delete_song(songs, index)


def exit_program_menu(file_path: str, songs: list[dict]) -> None:
    with open(file_path, "w", newline="", encoding="UTF-8") as file:
        json.dump(songs, file, indent=4)
    exit()


## Menu functions
def create_menu(file_path: str, songs: list[dict]) -> list[dict]:
    return [
        create_menu_row(1, "Ajouter une chanson", partial(add_song_menu, songs)),
        create_menu_row(2, "Voir les chansons", partial(show_songs_menu, songs)),
        create_menu_row(3, "Editer une chanson", partial(edit_song_menu, songs)),
        create_menu_row(4, "Supprimer une chanson", partial(delete_song_menu, songs)),
        create_menu_row(
            0, "Quitter le programme", partial(exit_program_menu, file_path, songs)
        ),
    ]


## Test
def main() -> None:
    dir_path = "./exercice/song_manager/datas"
    file_path = f"{dir_path}/songs.json"
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)
    if not os.path.exists(file_path):
        with open(file_path, "w", newline="") as file:
            json.dump([], file, indent=4)
    with open(file_path, "r", encoding="UTF-8") as file:
        songs: list[dict] = json.load(file)
    menu: list[dict] = create_menu(file_path, songs)
    show_menu(menu, "--- Gestionnaire de chansons ---")
    while True:
        ask_user_for_menu_input(menu)


if __name__ == "__main__":
    main()
