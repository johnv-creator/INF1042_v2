import random
def jouer_pierre_papier_ciseaux():
    print("=== JEU : PIERRE, PAPIER, CISEAUX ===")
    choix_possibles = ["pierre", "papier", "ciseaux"]
    victoires = 0
    defaites = 0
    egalites = 0
    while True:
        utilisateur = input("Choisissez (pierre, papier, ciseaux) ou tapez 'quitter' : ").strip().lower()

        if utilisateur == 'quitter':
            break

        if utilisateur not in choix_possibles:
            print("Choix invalide. Veuillez réessayer.")
            continue

        ordinateur = random.choice(choix_possibles)
        print(f"L'ordinateur a choisi : {ordinateur}")

        if utilisateur == ordinateur:
            print("Égalité !\n")
            egalites += 1
        elif (utilisateur == "pierre" and ordinateur == "ciseaux") or \
                (utilisateur == "papier" and ordinateur == "pierre") or \
                (utilisateur == "ciseaux" and ordinateur == "papier"):
            print("Vous avez gagné cette manche !\n")
            victoires += 1
        else:
            print("L'ordinateur a gagné cette manche.\n")
            defaites += 1

    print("\n=== BILAN FINAL ===")
    print(f"Victoires : {victoires}")
    print(f"Défaites : {defaites}")
    print(f"Égalités : {egalites}")


if __name__ == "__main__":
    jouer_pierre_papier_ciseaux()