from joueur import Joueur


def main():
    sara = Joueur("Sara")
    for _ in range(2):
        sara.marquer()
    print(f"{sara.nom} {sara.points}")


if __name__ == "__main__":
    main()
