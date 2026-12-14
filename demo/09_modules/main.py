# import adn
from adn import *

chaine_adn = saisie_chaine_adn("Saisir la chaine : ")
sequence = saisie_chaine_adn("Saisir la séquence : ")

print("Chaine :", chaine_adn)
print("Séquence : ", sequence)

occurrence = occurrence_sequence(sequence, chaine_adn)
pourcentage = pourcentage_sequence(sequence, chaine_adn, occurrence)

print(f"Il y a {round(pourcentage, 2)}% de {sequence} dans la chaine {chaine_adn} - {occurrence} occurence")