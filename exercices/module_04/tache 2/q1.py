import random
chemin_fichier = "valeurs.txt"
with open(chemin_fichier, "w", encoding="utf-8") as fichier:
    for compteur in range(1000):
        nombre_aleatoire = random.randint(0, 100000)
        fichier.write(str(nombre_aleatoire) + "\n")