import random
options = ["pierre","papier","ciseaux"]
choix_ordinateur = random.choice(options)
choix_utilisateur = input("choisissez (pierre,papier,ciseaux):")
if choix_utilisateur == choix_ordinateur :
    print("egalite")
else :
    print("choix differents !")