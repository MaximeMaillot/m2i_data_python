import random


def generate_random_taunt() -> str:
    taunts = [
        "Je ne suis pas énervé, juste déçu...",
        "Peut mieux faire.",
        "Coup dur pour Guillaume.",
        "Aïe Aïe Aïe...",
        "Moi j'aurai pas fais ça.",
    ]
    return taunts[random.randint(0, len(taunts) - 1)]


def nb_mystere(max_tries: int = 10, min_value: int = 1, max_value: int = 100) -> None:
    random_value = random.randint(min_value, max_value)
    print("Nous allons jouer à un jeu")
    print(
        f"Tu as {max_tries} essais pour trouver un nombre mystère entre {min_value} et {max_value}"
    )
    count = 0
    user_inputs = []
    user_input_min = min_value - 1
    user_input_max = max_value + 1
    while True:
        if count >= max_tries:
            print(f"C'est perdu, le nombre était {random_value}")
            return
        while True:
            try:
                user_input = int(input("Entrez votre nombre : "))
            except ValueError:
                print(f"Entrez un entier entre {min_value} et {max_value}")
                continue
            if user_input in user_inputs:
                print(f"{generate_random_taunt()} Tu as déjà entré ce nombre")
            elif user_input > user_input_max:
                print(
                    f"{generate_random_taunt()} Tu sais déjà que c'est inférieur à ça..."
                )
            elif user_input < user_input_min:
                print(
                    f"{generate_random_taunt()} Tu sais déjà que c'est supérieur à ça..."
                )
            elif min_value <= user_input <= max_value:
                count += 1
                user_inputs.append(user_input)
                ## update user min or max input
                if user_input <= random_value and user_input > user_input_min:
                    user_input_min = user_input
                elif user_input >= random_value and user_input < user_input_max:
                    user_input_max = user_input
                break
            else:
                print(f"Entrez un nombre entre {min_value} et {max_value}")
        if user_input == random_value:
            print(f"T'as gagné en {count} essai(s)")
            print(
                f"Tu as utilisé ces chiffres : {', '.join(str(i) for i in user_inputs)}"
            )
            return
        elif user_input < random_value:
            print("Le nombre mystère est plus grand !")
        else:
            print("Le nombre mystère est plus petit !")
        print(f"Nombre d'essai restant : {max_tries - count}")


def main():
    nb_mystere()


main()
