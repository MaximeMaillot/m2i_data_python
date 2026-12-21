# Exercices — Écrire ses premières classes

**Jour 5 · Module 2.** Deux ateliers : le second se fait après les explications sur `return` et les attributs de classe.

# Atelier 1

---

## Exercice 1 — Un livre  ·  *Très facile*

Créez une classe `Livre` qui reçoit un `titre` et un `auteur`. Créez le livre « Dune » de « Herbert », puis affichez son titre et son auteur.

**Sortie attendue :**

```
Dune
Herbert
```

---

## Exercice 2 — Du dictionnaire à la classe  ·  *Facile*

Transformez ce code en une classe `Joueur` avec une méthode `marquer()`. Le joueur Sara marque deux fois.

```python
joueur = {"nom": "Sara", "points": 0}

def marquer(j):
    j["points"] = j["points"] + 1
```

**Sortie attendue :**

```
Sara 2
```

---

## Exercice 3 — Deux chiens  ·  *Un peu plus dur*

Créez une classe `Chien` (nom, âge) avec `vieillir()`. Créez Rex (3 ans) et Bella (5 ans). Seul Rex vieillit. Affichez les deux.

**Sortie attendue :**

```
Rex 4
Bella 5
```

# Atelier 2

---

## Exercice 4 — Rectangle  ·  *Très facile*

Créez `Rectangle(largeur, hauteur)` avec `aire()` et `perimetre()`. Affichez les deux pour un rectangle 3 sur 4.

**Sortie attendue :**

```
12
14
```

---

## Exercice 5 — Étudiant  ·  *Facile*

Créez `Etudiant(nom)` avec une liste `notes` vide, `ajouter(note)` et `moyenne()`. Sara reçoit 15 et 11. Affichez son nom et sa moyenne.

**Sortie attendue :**

```
Sara 13.0
```

---

## Exercice 6 — Billets numérotés  ·  *Un peu plus dur*

Créez `Billet()` dont chaque nouvel objet reçoit le numéro suivant : 1, 2, 3. Créez trois billets et affichez leurs numéros.

**Sortie attendue :**

```
1 2 3
```

