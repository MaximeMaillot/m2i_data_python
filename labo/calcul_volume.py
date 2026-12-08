import math

from utils.input_value_until_success import input_value_until_success

print("Calcul du volume d'un cône droit")
hauteur = input_value_until_success("Entrez la hauteur : ")
rayon = input_value_until_success("Entrez le rayon : ")


def calcul_volume(hauteur, rayon):
    return 1 / 3 * math.pi * rayon * rayon * hauteur
