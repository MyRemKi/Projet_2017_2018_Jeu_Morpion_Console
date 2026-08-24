"""Contient les classes et fonctions de base du jeu du Morpion."""


class Plateau:
    def __init__(self):
        self.cases = [" " for _ in range(9)]

    def afficher(self):
        separateur = "  +---+---+---+"
        print()
        print("    " + "   ".join(str(colonne + 1) for colonne in range(3)))
        print(separateur)
        for ligne in range(3):
            cellules = self.cases[ligne * 3:ligne * 3 + 3]
            print(f"{ligne + 1} | " + " | ".join(cellules) + " |")
            print(separateur)
        print()

    def case_libre(self, position):
        return self.cases[position] == " "

    def placer(self, position, symbole):
        if self.case_libre(position):
            self.cases[position] = symbole
            return True
        return False

    def plein(self):
        return " " not in self.cases

    def cases_libres(self):
        return [i for i in range(9) if self.cases[i] == " "]

    def gagnant(self):
        combinaisons = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # lignes
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # colonnes
            (0, 4, 8), (2, 4, 6),             # diagonales
        ]
        for a, b, c in combinaisons:
            if self.cases[a] != " " and self.cases[a] == self.cases[b] == self.cases[c]:
                return self.cases[a]
        return None


class Joueur:
    def __init__(self, nom, symbole):
        self.nom = nom
        self.symbole = symbole

    def jouer(self, plateau):
        position = demander_position(plateau)
        plateau.placer(position, self.symbole)


def demander_coordonnee(nom):
    while True:
        saisie = input(f"{nom} (1-3) : ")
        if not saisie.isdigit() or not (1 <= int(saisie) <= 3):
            print("Veuillez entrer un nombre entre 1 et 3.")
            continue
        return int(saisie) - 1


def demander_position(plateau):
    while True:
        ligne = demander_coordonnee("Ligne")
        colonne = demander_coordonnee("Colonne")
        position = colonne * 3 + ligne
        if not plateau.case_libre(position):
            print("Cette case est déjà occupée.")
            continue
        return position


def afficher_regles():
    print("Indiquez la ligne (1-3) puis la colonne (1-3) de la case où jouer.")
