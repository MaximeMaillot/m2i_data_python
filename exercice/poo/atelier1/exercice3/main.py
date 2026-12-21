from exercice.poo.atelier1.exercice3.chien import Chien


def main():
    rex = Chien("Rex", 3)
    bella = Chien("Bella", 5)
    rex.vieillir()
    print(rex)
    print(bella)


if __name__ == "__main__":
    main()
