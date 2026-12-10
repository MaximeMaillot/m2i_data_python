# Exercice de révision : la boulangerie "Le Bon Pain"

Cet exercice reprend toutes les notions vues jusqu'ici : variables, `input` / `print`, opérateurs, conditions, boucles, fonctions, listes, tuples et dictionnaires.

Il est progressif : chaque partie s'appuie sur la précédente et la dernière les réunit dans un vrai petit programme.

Pour toutes les saisies, on suppose que l'utilisateur tape bien un nombre quand on lui en demande un.

---

## Partie 1 : variables, opérateurs et conditions

### 1.1 Le ticket rapide

Une baguette coûte `1.20` €.

- Demande le prénom du client et le nombre de baguettes voulues.
- Calcule le prix total.
- Affiche : `Merci [prenom], 3 baguette(s) pour 3.60 €`

### 1.2 Les boîtes de viennoiseries

Les viennoiseries sont vendues dans des boîtes de 6.

- Demande combien de croissants le client veut.
- Affiche le nombre de boîtes pleines et le nombre de croissants restants.

```
Croissants : 20
3 boîte(s) pleine(s) et 2 croissant(s) en vrac
```

### 1.3 La carte de fidélité

- Demande le nombre de points de fidélité du client et le montant de sa commande.
- Affiche son niveau :
  - 100 points ou plus : `Or`
  - de 50 à 99 points : `Argent`
  - moins de 50 points : `Bronze`
- Un client a droit à 10 % de remise si **il est Or ET que sa commande dépasse 20 €**, **OU** si sa commande dépasse 50 €.
- Affiche le montant à payer.

---

## Partie 2 : les boucles

### 2.1 Le tableau des prix

Un croissant coûte `1.10` €. Avec une boucle `for`, affiche le prix pour 1 à 10 croissants :

```
1 croissant(s) : 1.10 €
2 croissant(s) : 2.20 €
...
10 croissant(s) : 11.00 €
```

Puis affiche uniquement les quantités paires (2, 4, 6, 8, 10) en utilisant le **pas** de `range`.

### 2.2 La quantité valide

Demande une quantité de baguettes. Tant que la quantité n'est pas comprise entre 1 et 50, affiche `Quantité invalide` et redemande.

### 2.3 La caisse enregistreuse

Avec une boucle `while True`, demande des prix d'articles un par un :

- si l'utilisateur tape `0`, la boucle s'arrête (`break`) ;
- si le prix est négatif, affiche `Prix ignoré` et passe à l'article suivant (`continue`) ;
- sinon, ajoute le prix au total.

À la fin, affiche le nombre d'articles comptés et le total.

---

## Partie 3 : les fonctions

### 3.1 Calculer un prix

Écris une fonction `calculer_prix(prix_unitaire, quantite, remise=0)` qui **retourne** le prix total après remise (la remise est un pourcentage : `10` veut dire 10 %).

```python
print(calculer_prix(1.20, 5))       # 6.0
print(calculer_prix(1.20, 5, 10))   # 5.4
```

### 3.2 Le niveau de stock

Écris une fonction `niveau_stock(quantite)` qui retourne :

- `"RUPTURE"` si la quantité vaut 0,
- `"FAIBLE"` si elle est inférieure à 10,
- `"OK"` sinon.

### 3.3 Le nombre de boîtes

Écris une fonction `nombre_boites(quantite, taille_boite=6)` qui retourne le nombre de boîtes **nécessaires** (une boîte entamée compte comme une boîte).

```python
print(nombre_boites(12))      # 2
print(nombre_boites(13))      # 3
print(nombre_boites(13, 4))   # 4
```

---

## Partie 4 : listes et tuples

Voici les montants des commandes du jour :

```python
commandes = [3.50, 12.00, 7.80, 1.20, 25.40, 9.90]
```

### 4.1 Manipuler la liste

Dans l'ordre :

1. Affiche la première et la dernière commande.
2. Une nouvelle commande de `14.60` € arrive : ajoute-la à la fin.
3. Une commande prioritaire de `30.00` € doit être placée en premier.
4. Deux commandes arrivent ensemble : `[4.20, 6.30]`. Ajoute-les d'un coup.
5. La commande de `1.20` € est annulée : retire-la par sa valeur.
6. Retire la commande à l'index 2 et affiche le montant retiré.
7. Affiche la liste finale.

### 4.2 Statistiques sans fonctions toutes faites

Sans utiliser `sum`, `max` ni `min`, mais avec une boucle `for` :

- calcule le total des commandes ;
- trouve la commande la plus chère ;
- compte les commandes de plus de 10 €.

### 4.3 Une fonction qui retourne plusieurs valeurs

Écris une fonction `statistiques(montants)` qui retourne un **tuple** `(total, moyenne, maximum)`.

- Récupère les trois valeurs dans trois variables (unpacking) et affiche-les.
- Rappelle la fonction en ne gardant que le total et le maximum (utilise `_` pour la moyenne).

---

## Partie 5 : les dictionnaires

### 5.1 Un produit

```python
produit = {"nom": "Eclair", "prix": 2.80, "stock": 8, "categorie": "patisserie"}
```

1. Affiche `Eclair : 2.80 €`.
2. Augmente son prix de 5 %.
3. Ajoute une clé `"bio"` qui vaut `True`.
4. Supprime la clé `"categorie"`.
5. Affiche toutes les paires clé / valeur avec une boucle.

### 5.2 Le catalogue

```python
catalogue = [
    {"nom": "Baguette", "prix": 1.20, "stock": 40, "categorie": "pain"},
    {"nom": "Pain complet", "prix": 2.10, "stock": 0, "categorie": "pain"},
    {"nom": "Croissant", "prix": 1.10, "stock": 25, "categorie": "viennoiserie"},
    {"nom": "Pain au chocolat", "prix": 1.30, "stock": 20, "categorie": "viennoiserie"},
    {"nom": "Eclair", "prix": 2.80, "stock": 8, "categorie": "patisserie"},
    {"nom": "Tarte aux pommes", "prix": 3.50, "stock": 5, "categorie": "patisserie"},
]
```

1. Affiche chaque produit sur une ligne, avec son niveau de stock (réutilise `niveau_stock`) :
   `Baguette | 1.20 € | stock : 40 (OK)`
2. Calcule la valeur totale du stock (prix x stock de chaque produit).
3. Écris une fonction `rechercher_produit(catalogue, nom)` qui retourne le dictionnaire du produit (sans tenir compte des majuscules), ou `None` s'il n'existe pas.

### 5.3 Compter par catégorie

Construis un dictionnaire qui compte le nombre de produits par catégorie, puis affiche-le :

```python
{"pain": 2, "viennoiserie": 2, "patisserie": 2}
```

> Astuce : si la catégorie n'est pas encore une clé du dictionnaire, on la crée à 1, sinon on ajoute 1.

---

## Partie 6 : synthèse, la caisse de la boulangerie

On réunit tout dans un programme en console. Le **panier** du client est un dictionnaire `{nom_du_produit: quantite}`.

Le programme affiche ce menu et boucle jusqu'à ce que l'utilisateur quitte :

```
=== LE BON PAIN ===
1. Afficher le catalogue
2. Ajouter un produit au panier
3. Afficher le panier
4. Valider la commande
5. Réapprovisionner un produit
6. Alertes de stock
0. Quitter
```

### Détails de chaque option

1. **Afficher le catalogue** : comme en 5.2.
2. **Ajouter au panier** : demande le nom du produit et la quantité.
   - Si le produit n'existe pas : message d'erreur.
   - Si le stock est insuffisant : message `Stock insuffisant, il reste X`.
   - Sinon : ajoute la quantité au panier (si le produit y est déjà, on additionne) et retire-la du stock.
3. **Afficher le panier** : une ligne par produit avec la quantité et le sous-total, puis le total.
   - Si le panier est vide : `Panier vide`.
4. **Valider la commande** :
   - Remise de 5 % si le total est d'au moins 20 €.
   - Affiche un ticket avec le détail, la remise et le total à payer.
   - Ajoute le montant au chiffre d'affaires du jour, puis vide le panier.
5. **Réapprovisionner** : demande un nom de produit et une quantité à ajouter au stock.
6. **Alertes de stock** : affiche uniquement les produits en `FAIBLE` ou `RUPTURE`.
7. **Quitter** (`0`) : affiche le chiffre d'affaires du jour et un message d'au revoir.

Si le choix est invalide, affiche `Choix invalide`.

### Contraintes

- Chaque option du menu est une **fonction**.
- Réutilise les fonctions des parties précédentes (`niveau_stock`, `calculer_prix`, `rechercher_produit`).
- Pas de variable globale modifiée dans les fonctions : on passe le catalogue et le panier en paramètres.
