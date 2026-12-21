from livre import Livre


def main():
    dune = Livre("Dune", "Auteur1")
    herbert = Livre("Herbert", "Auteur2")
    print(dune.titre)
    print(herbert.titre)


if __name__ == "__main__":
    main()
