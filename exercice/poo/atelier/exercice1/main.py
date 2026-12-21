from livre import Livre


def main():
    dune = Livre("Dune", "Herbert")
    print(dune.titre + " " + dune.auteur)


if __name__ == "__main__":
    main()
