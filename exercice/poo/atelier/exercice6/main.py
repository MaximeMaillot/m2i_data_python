from billet import Billet


def main():
    billets = []
    for _ in range(3):
        billets.append(Billet())
    print(" ".join(map(str, billets)))


if __name__ == "__main__":
    main()
