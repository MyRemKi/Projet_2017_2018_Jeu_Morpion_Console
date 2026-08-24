# Projet_2017_2018_Jeu_Morpion_Console

Jeu de Morpion (Tic-Tac-Toe) en Python, jouable dans le terminal, avec un mode Joueur contre Joueur et un mode Joueur contre IA.

## Objectif du projet

Ce projet propose une implémentation simple et lisible du jeu du Morpion en console, avec :

1. Un plateau 3x3 affichant clairement les coordonnées (ligne / colonne) à saisir.
2. Un mode **Joueur contre Joueur (JcJ)**.
3. Un mode **Joueur contre IA (JcIA)**, où l'IA joue via un petit arbre de décision (algorithme minimax) et ne perd jamais.

## Contexte et état d'avancement

Le projet initial date de l'année scolaire 2017-2018 et n'avait pas été terminé. Il a été repris et complété avec un moteur de jeu fonctionnel et une intelligence artificielle basée sur minimax, absente de la version d'origine.

## Structure du dépôt

```
Projet_2017_2018_Jeu_Morpion_Console/
├── main.py        # Point d'entrée : menu (JcJ/JcIA) et boucle de partie
├── morpion.py      # Classes et fonctions de base (Plateau, Joueur, affichage, saisie)
├── BotPlayer.py    # IA du bot : arbre de décision minimax
└── README.md
```

## Description des fichiers

### `main.py`
Point d'entrée du programme. Propose un menu pour choisir le mode de jeu (JcJ ou JcIA), crée les joueurs correspondants et fait tourner la boucle de partie jusqu'à victoire ou match nul, avec possibilité de rejouer.

### `morpion.py`
Contient les classes et fonctions de base :
- `Plateau` : grille 3x3, affichage avec coordonnées ligne/colonne, détection de victoire et de match nul.
- `Joueur` : joueur humain, demande sa position via la console.
- Fonctions de saisie et de validation des coordonnées.

### `BotPlayer.py`
Contient `BotPlayer`, l'IA du jeu. Elle explore récursivement l'arbre des coups possibles via l'algorithme **minimax** pour toujours choisir le coup optimal : elle ne perd jamais et gagne dès que l'adversaire commet une erreur.

## Dépendances

Aucune dépendance externe : le jeu utilise uniquement la bibliothèque standard de **Python 3**.

## Lancement

```bash
python main.py
```

## Pistes d'évolution

- Ajouter une difficulté réglable pour l'IA (minimax limité en profondeur, ou coups aléatoires).
- Sauvegarder un historique des scores entre les parties.
- Proposer une interface graphique en complément du mode console.
