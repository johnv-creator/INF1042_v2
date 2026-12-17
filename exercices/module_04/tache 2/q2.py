try:
    with open("valeurs.txt", "r") as fichier:
        valeurs = []
        for ligne in fichier:
            valeurs.append(int(ligne.strip()))

    valeur_max = max(valeurs)
    valeur_min = min(valeurs)
    moyenne = sum(valeurs) / len(valeurs)

    print("Valeur maximale :", valeur_max)
    print("Valeur minimale :", valeur_min)
    print("Moyenne :", moyenne)

except FileNotFoundError:
    print("Erreur : le fichier valeurs.txt est introuvable. Exécutez d'abord q1.py.")