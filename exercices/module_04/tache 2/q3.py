try:
    with open("valeurs.txt", "r") as entree, \
         open("bas.txt", "w") as fichier_bas, \
         open("haut.txt", "w") as fichier_haut:
        for ligne in entree:
            valeur = int(ligne.strip())
            if valeur < 50000:
                fichier_bas.write(f"{valeur}\n")
            else:
                fichier_haut.write(f"{valeur}\n")

    print("Fichiers bas.txt et haut.txt créés.")

except FileNotFoundError:
    print("Erreur : le fichier valeurs.txt est introuvable. Exécutez d'abord q1.py.")