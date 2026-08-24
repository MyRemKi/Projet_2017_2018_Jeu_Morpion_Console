"""
Fichier en plus ajouté aui programme pour compléter le projet qui n'était pas terminé à l'année 2017-2018.
Contient l'IA du bot (BotPlayer) qui joue au Morpion à l'aide d'un petit
arbre de décision (algorithme minimax)."""


class BotPlayer:
    def __init__(self, nom, symbole, symbole_adverse):
        self.nom = nom
        self.symbole = symbole
        self.symbole_adverse = symbole_adverse

    def jouer(self, plateau):
        position = self.meilleur_coup(plateau)
        plateau.placer(position, self.symbole)
        ligne, colonne = divmod(position, 3)
        print(f"{self.nom} joue en ligne {ligne + 1}, colonne {colonne + 1}.")

    def meilleur_coup(self, plateau):
        """Teste chaque coup possible et garde celui avec le meilleur score."""
        meilleur_score = None
        meilleure_position = None
        for position in plateau.cases_libres():
            plateau.cases[position] = self.symbole
            score = self.minimax(plateau, profondeur=0, joueur_max=False)
            plateau.cases[position] = " "
            if meilleur_score is None or score > meilleur_score:
                meilleur_score = score
                meilleure_position = position
        return meilleure_position

    def minimax(self, plateau, profondeur, joueur_max):
        """Parcourt l'arbre des coups possibles et retourne le score de la
        position (positif = avantage pour le bot, négatif = avantage pour
        l'adversaire)."""
        gagnant = plateau.gagnant()
        if gagnant == self.symbole:
            return 10 - profondeur
        if gagnant == self.symbole_adverse:
            return profondeur - 10
        if plateau.plein():
            return 0

        if joueur_max:
            meilleur_score = -100
            for position in plateau.cases_libres():
                plateau.cases[position] = self.symbole
                score = self.minimax(plateau, profondeur + 1, False)
                plateau.cases[position] = " "
                meilleur_score = max(meilleur_score, score)
            return meilleur_score
        else:
            pire_score = 100
            for position in plateau.cases_libres():
                plateau.cases[position] = self.symbole_adverse
                score = self.minimax(plateau, profondeur + 1, True)
                plateau.cases[position] = " "
                pire_score = min(pire_score, score)
            return pire_score
