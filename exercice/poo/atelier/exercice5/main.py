from etudiant import Etudiant


def main():
    sara = Etudiant("Sara")
    sara.ajouter(15)
    sara.ajouter(11)
    print(f"{sara.nom} {sara.moyenne()}")


if __name__ == "__main__":
    main()
