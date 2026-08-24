"""Point d'entrée du jeu du Morpion : menu et boucle de partie."""

from morpion import Plateau, Joueur, afficher_regles
from BotPlayer import BotPlayer


def choisir_mode():
    print("=== MORPION ===")
    print("1. Joueur contre Joueur (JcJ)")
    print("2. Joueur contre IA (JcIA)")
    while True:
        choix = input("Votre choix (1 ou 2) : ")
        if choix in ("1", "2"):
            return choix
        print("Choix invalide, entrez 1 ou 2.")


def creer_joueurs(mode):
    joueur1 = Joueur("Joueur 1", "X")
    if mode == "1":
        joueur2 = Joueur("Joueur 2", "O")
    else:
        joueur2 = BotPlayer("IA", "O", "X")
    return joueur1, joueur2


def jouer_partie():
    plateau = Plateau()
    mode = choisir_mode()
    joueur1, joueur2 = creer_joueurs(mode)
    joueurs = [joueur1, joueur2]

    afficher_regles()
    plateau.afficher()

    tour = 0
    while True:
        joueur_actuel = joueurs[tour % 2]
        print(f"--- Tour de {joueur_actuel.nom} ({joueur_actuel.symbole}) ---")
        joueur_actuel.jouer(plateau)
        plateau.afficher()

        gagnant = plateau.gagnant()
        if gagnant is not None:
            print(f"{joueur_actuel.nom} a gagné !")
            break
        if plateau.plein():
            print("Match nul !")
            break

        tour += 1


def main():
    rejouer = "o"
    while rejouer == "o":
        jouer_partie()
        rejouer = input("Voulez-vous rejouer ? (o/n) : ").strip().lower()
    print("Merci d'avoir joué !")


if __name__ == "__main__":
    main()
