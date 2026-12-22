# TP — La boutique de Léa

**Jour 5 · TP de synthèse des modules 2 à 5.**
Durée indicative : 3 heures. Travail individuel ou en binôme.

---

## Le contexte

Léa tient une petite boutique de matériel informatique. Son ancien logiciel de caisse ne fonctionne plus ; il ne lui
reste qu'un export de son catalogue, une ligne de texte par produit. Elle vous demande d'écrire le cœur d'un nouveau
programme : gérer ses produits, préparer les paniers de ses clients et valider leurs commandes sans jamais vendre ce
qu'elle n'a pas en stock.

Le programme qui utilise votre travail est déjà écrit : c'est `fourni/main.py`. Votre mission est d'écrire les
classes qui le font fonctionner.

---

## Les objectifs

À la fin de ce TP, vous aurez montré que vous savez :

- **modéliser** un problème réel avec plusieurs classes qui travaillent ensemble ;
- donner à chaque classe des **attributs** et des **méthodes** qui renvoient un résultat ;
- utiliser une donnée **commune à tous les objets** d'une classe ;
- écrire des méthodes qui ne dépendent pas d'un objet précis : une **autre façon de créer un objet**, et une
  **vérification** qui n'a pas besoin d'objet ;
- **protéger** les données d'un objet, pour qu'aucune valeur absurde ne puisse y entrer ;
- rendre vos objets **naturels à utiliser** : les afficher avec `print`, les comparer avec `==`, les trier avec
  `sorted`, les mesurer avec `len`, les additionner avec `+`.

---

## Ce qui vous est fourni

- `fourni/main.py` : le **programme de recette**. Il contient les données du catalogue, crée les objets, appelle
  leurs méthodes et affiche les résultats. Chaque partie est précédée d'un commentaire qui dit ce qu'elle vérifie.
- La **sortie attendue**, en fin d'énoncé.

---

## Ce que vous devez livrer

Un dossier contenant :

| Fichier | Contenu |
|---|---|
| `produit.py` | la classe `Produit` |
| `catalogue.py` | la classe `Catalogue` |
| `panier.py` | la classe `Panier` |
| `main.py` | le fichier fourni, **non modifié** |
| `reponses.md` | vos réponses aux questions de la fin de l'énoncé |

Le TP est réussi quand `python3 main.py` affiche **exactement** la sortie attendue, caractère pour caractère.

---

## Les exigences

### Le produit

1. Un produit a un **nom**, un **prix** et une **quantité en stock**.
2. Chaque produit reçoit à sa création une **référence** : 1 pour le premier produit créé, 2 pour le suivant, et
   ainsi de suite. La classe doit pouvoir dire à tout moment **combien de produits ont été créés**.
3. On doit pouvoir créer un produit **directement à partir d'une ligne d'export** (`"Clavier;49.90;12"`), sans
   découper la ligne dans le programme principal.
4. On doit pouvoir **vérifier qu'une ligne d'export est correcte**, sans créer de produit. Une ligne est correcte si
   elle contient exactement trois informations, un prix strictement positif et un stock positif ou nul. Vous pouvez
   considérer que, lorsqu'une ligne contient trois informations, le prix et le stock sont bien des nombres.
5. Le prix se **lit** et se **modifie** comme une simple donnée (`produit.prix`, `produit.prix = 39.90`). Un prix
   nul ou négatif est **refusé** : un message s'affiche et le prix ne change pas.
6. Le stock se **lit** comme une simple donnée, mais le programme principal **ne peut pas l'écrire directement**.
   Il ne change que de deux façons : un **réapprovisionnement** (une quantité nulle ou négative est refusée, avec un
   message) et une **vente** (on ne peut pas retirer plus que le stock disponible).
7. `print(produit)` affiche une ligne lisible : référence, nom, prix avec deux décimales, stock.
8. Deux produits sont **égaux** s'ils ont le même nom, **sans tenir compte des majuscules** : `souris` et `Souris`
   sont le même produit.
9. Une liste de produits peut être **triée par prix croissant** avec `sorted`.

### Le catalogue

10. Le catalogue regroupe les produits de la boutique. `len(catalogue)` donne le nombre de produits.
11. Il se **charge à partir des lignes d'export** : une ligne correcte devient un produit, une ligne incorrecte est
    signalée et ignorée.
12. Il **refuse les doublons** : un produit égal à un produit déjà présent n'est pas ajouté, et un message le signale.
13. On peut **chercher un produit par son nom**, sans tenir compte des majuscules. Si aucun produit ne porte ce nom,
    la recherche renvoie `None`.
14. Il s'**affiche** trié par prix croissant, un produit par ligne.

### Le panier

15. Un panier appartient à un **client** (son nom) et contient des produits, chacun avec une **quantité**.
16. Ajouter un produit déjà présent **augmente sa quantité** au lieu de créer une deuxième ligne.
17. Un ajout est **refusé**, avec un message, si la quantité est nulle ou négative, ou si la quantité totale de ce
    produit dans le panier dépasserait le stock disponible.
18. `len(panier)` donne le **nombre total d'articles** (2 souris et 1 clavier : 3 articles).
19. Le panier calcule son **total** en euros.
20. `print(panier)` affiche le client, le nombre d'articles et le total avec deux décimales, puis une ligne par
    produit.
21. `panier1 + panier2` donne un **nouveau panier**, qui réunit les deux ; son client s'appelle
    `"client1 + client2"`. Les deux paniers de départ **ne changent pas**.
22. **Valider** un panier retire du stock les quantités achetées, puis vide le panier. Si, au moment de la
    validation, un seul des produits n'a plus assez de stock, **toute la commande est refusée** : aucun stock ne
    change et le panier reste intact. Dans les deux cas, un message indique le résultat.

---

## Les contraintes

- **Ne modifiez pas `main.py`.** Si votre sortie diffère, c'est vos classes qu'il faut corriger.
- **Une classe par fichier**, avec les noms de fichiers et de classes indiqués plus haut.
- Le programme principal ne fait **aucun calcul** et **aucune vérification** : tout ce qui concerne un produit, un
  catalogue ou un panier se trouve dans la classe correspondante.
- **Aucune valeur absurde** ne doit pouvoir entrer dans un objet, même au moment de sa création.
- Utilisez **uniquement les notions vues en formation** jusqu'au module 5 du jour 5. Sont en particulier exclus :
  l'héritage, les dataclasses et les énumérations, `raise`, `try`, `pass`, `with`, `lambda`, les compréhensions de
  liste et `isinstance`.
- Aucun `import` en dehors de vos propres fichiers.
- Pas de `input()` : le programme s'exécute sans intervention.
- Chaque classe et chaque méthode porte un **commentaire** qui dit à quoi elle sert.

---

## Les jalons de validation

Avancez partie par partie : chaque jalon correspond aux parties de la sortie attendue qui doivent déjà être exactes.

| Jalon | Parties exactes | Exigences concernées |
|---|---|---|
| 1 | 1 et 2 | 1 à 4, 7 à 14 |
| 2 | 3 | 5, 6 |
| 3 | 4 et 5 | 15 à 21 |
| 4 | 6 et 7 | 22 |

Tant que vos classes ne sont pas complètes, vous pouvez mettre en commentaire la fin de `main.py` pour vérifier les
premiers jalons. Le fichier rendu, lui, doit être identique à l'original.

---

## Les questions

Répondez dans `reponses.md`, en quelques lignes chacune.

1. La sortie du bilan montre des références 1, 2, 3 et 5, mais pas de 4. Pourquoi ? Est-ce un défaut ?
2. Pourquoi la vérification d'une ligne d'export n'a-t-elle pas besoin d'un produit pour fonctionner ?
3. Le programme principal écrit `ecran.prix = -50`. Quelle partie de votre code s'exécute à ce moment-là, et
   comment le prix reste-t-il intact ?
4. Pour refuser un doublon, comment le catalogue sait-il que `souris` et `Souris` sont le même produit ?

---

## La grille d'évaluation

| Critère | Points |
|---|---|
| La sortie est identique à la sortie attendue | 7 |
| Le stock et le prix ne peuvent jamais contenir de valeur absurde, ni être contournés depuis le programme principal | 4 |
| Chaque notion des modules 2 à 5 est utilisée au moins une fois, là où elle est pertinente | 4 |
| Le code est lisible : noms clairs, méthodes courtes, commentaires utiles, une classe par fichier | 2 |
| Les réponses aux questions sont justes et justifiées | 3 |
| **Total** | **20** |

---

## La sortie attendue

```
--- 1. Chargement
Ligne ignorée : Webcam;-10;4
Ligne ignorée : Tapis
Doublon refusé : souris
4 produits
--- 2. Catalogue, du moins cher au plus cher
#2 Souris - 19.90 € (stock : 30)
#1 Clavier - 49.90 € (stock : 12)
#5 Casque - 59.00 € (stock : 2)
#3 Ecran - 189.00 € (stock : 5)
--- 3. Données protégées
Prix refusé pour Ecran : -50
Quantité refusée : 0
#3 Ecran - 179.00 € (stock : 8)
--- 4. Paniers
Stock insuffisant pour Casque : 2 disponible(s)
Panier de Sara : 3 article(s), 89.70 €
  1 x Clavier
  2 x Souris
Panier de Omar : 2 article(s), 198.90 €
  1 x Souris
  1 x Ecran
--- 5. Fusion
Panier de Sara + Omar : 5 article(s), 288.60 €
  1 x Clavier
  3 x Souris
  1 x Ecran
3 2 5
--- 6. Validation
Commande de Sara + Omar validée
0
Commande de Nadia validée
Commande de Karim refusée : stock insuffisant pour Casque
2
--- 7. Bilan
#2 Souris - 19.90 € (stock : 27)
#1 Clavier - 49.90 € (stock : 11)
#5 Casque - 59.00 € (stock : 0)
#3 Ecran - 179.00 € (stock : 7)
5 produits créés
```
