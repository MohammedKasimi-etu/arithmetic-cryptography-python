# 🔐 Arithmetic & Classical Cryptography

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Interface-Tkinter-2B6D8F?style=flat-square)
![Tests](https://img.shields.io/badge/Tests-unittest-20865A?style=flat-square)

Projet académique réalisé dans le cadre du module **1ARITH à SUPINFO**, consacré à l'implémentation et à la visualisation d'algorithmes de chiffrement classiques en Python.

## Fonctionnalités

- **Chiffrement en vagues (Rail Fence)** : répartition des caractères suivant un motif en zigzag, avec un nombre de lignes et un décalage initial configurables.
- **Chiffrement à deux alphabets mobiles** : substitution des lettres et permutation des alphabets après chaque caractère, avec déchiffrement et réinitialisation des clés.
- **Interfaces graphiques Tkinter** pour saisir un texte, modifier les paramètres, chiffrer, déchiffrer et visualiser le motif.
- **Tests unitaires** sans dépendance externe.

## Exemple de chiffrement en vagues

Avec trois lignes, sans décalage :

```text
B   O   O   
 O J U M N E
  N   R   D 
```

Entrée : `BONJOURMONDE`  
Résultat : `BOOOJUMNENRD`

La grille est parcourue ligne par ligne pour produire le texte chiffré. Le déchiffrement reconstitue le motif initial.

## Structure du dépôt

| Fichier | Rôle |
| --- | --- |
| `arith1.py` | Chiffrement en vagues basé sur une grille, interface Tkinter |
| `arith2.py` | Chiffrement par deux alphabets mobiles, démonstration console |
| `arith3.py` | Variante utilisant une liste de positions, interface graphique et visualisation |
| `test_arith.py` | Tests des algorithmes et des paramètres |

## Démarrage

Prérequis : Python 3 et Tkinter (inclus avec la plupart des installations Windows et macOS ; sous Debian/Ubuntu, installer `python3-tk` si nécessaire).

```bash
git clone https://github.com/MohammedKasimi-etu/arithmetic-cryptography-python.git
cd arithmetic-cryptography-python
```

Lancer les démonstrations :

```bash
python arith1.py   # Interface de chiffrement en vagues
python arith2.py   # Démonstration console à deux alphabets
python arith3.py   # Deuxième interface et visualisation graphique
```

Lancer les tests :

```bash
python -m unittest -v
```

## Points techniques

- Programmation orientée objet : encapsulation des paramètres et des opérations.
- Manipulation de chaînes, tableaux et listes ; parcours d'un motif périodique.
- Validation des paramètres et vérification de la réversibilité sur plusieurs décalages.
- Séparation des démonstrations et du code importable pour les tests.

Les exemples utilisent des textes neutres. Les algorithmes présentés sont **pédagogiques** et ne sont pas destinés à protéger des informations sensibles en production.

**Auteur :** Mohammed KASIMI  
**Formation :** SUPINFO Lyon — Bachelor of Engineering
